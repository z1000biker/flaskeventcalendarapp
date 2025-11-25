import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score, mean_squared_error
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import requests
import urllib.parse
from datetime import datetime, timedelta
from geopy.distance import great_circle
import threading
import warnings

warnings.simplefilter(action='ignore', category=FutureWarning)

GREECE_LAT = 38.0
GREECE_LON = 23.0
GREECE_RADIUS_KM = 2000

def calculate_sun_params(lat, lon, dt):
    # Returns elevation
    day_of_year = dt.timetuple().tm_yday
    hour = dt.hour + dt.minute / 60.0 + dt.second / 3600.0
    
    gamma = (2 * np.pi / 365) * (day_of_year - 1 + (hour - 12) / 24)
    
    eqtime = 229.18 * (0.000075 + 0.001868 * np.cos(gamma) - 0.032077 * np.sin(gamma) \
             - 0.014615 * np.cos(2 * gamma) - 0.040849 * np.sin(2 * gamma))
    
    decl = 0.006918 - 0.399912 * np.cos(gamma) + 0.070257 * np.sin(gamma) \
           - 0.006758 * np.cos(2 * gamma) + 0.000907 * np.sin(2 * gamma) \
           - 0.002697 * np.cos(3 * gamma) + 0.00148 * np.sin(3 * gamma)
    
    time_offset = eqtime + 4 * lon
    tst = hour * 60 + time_offset
    solar_hour_angle = (tst / 4) - 180
    solar_hour_angle = solar_hour_angle * np.pi / 180
    
    lat_rad = lat * np.pi / 180
    
    zenith = np.arccos(np.sin(lat_rad) * np.sin(decl) + \
             np.cos(lat_rad) * np.cos(decl) * np.cos(solar_hour_angle))
    
    elevation = 90 - (zenith * 180 / np.pi)
    return elevation

def get_season(month):
    # 0: Winter, 1: Equinox, 2: Summer (Northern Hemisphere)
    if month in [5, 6, 7, 8]: # Summer (Es peak)
        return 2
    elif month in [3, 4, 9, 10]: # Equinox (TEP peak)
        return 1
    else:
        return 0

class PropagationPredictorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Πρόβλεψη Διάδοσης HF/VHF - Ελλάδα (v7.0 WARC/VHF/Tropo)")
        self.root.geometry("1600x950")
        
        self.wspr_data = None
        self.solar_data = None
        self.weather_data = None
        self.predictor = None
        self.feature_names = {}
        self.band_stats = {}
        
        self.create_widgets()
        
    def create_widgets(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        title = ttk.Label(main_frame, text="🇬🇷 ΠΡΟΒΛΕΨΗ ΔΙΑΔΟΣΗΣ (HF/WARC + 6m/2m + Tropo)", 
                         font=('Arial', 16, 'bold'))
        title.grid(row=0, column=0, columnspan=3, pady=10)
        
        control_frame = ttk.LabelFrame(main_frame, text="Έλεγχος", padding="10")
        control_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(control_frame, text="Ημέρες:").grid(row=0, column=0, sticky=tk.W, padx=5)
        self.days_var = tk.StringVar(value="30")
        ttk.Entry(control_frame, textvariable=self.days_var, width=10).grid(row=0, column=1, padx=5)
        
        ttk.Label(control_frame, text="Όριο:").grid(row=0, column=2, sticky=tk.W, padx=5)
        self.limit_var = tk.StringVar(value="100000")
        ttk.Entry(control_frame, textvariable=self.limit_var, width=10).grid(row=0, column=3, padx=5)
        
        btn_frame = ttk.Frame(control_frame)
        btn_frame.grid(row=1, column=0, columnspan=4, pady=10)
        
        self.fetch_btn = ttk.Button(btn_frame, text="1. Λήψη Δεδομένων", 
                                    command=self.fetch_data, width=20)
        self.fetch_btn.grid(row=0, column=0, padx=5)
        
        self.train_btn = ttk.Button(btn_frame, text="2. Εκπαίδευση", 
                                    command=self.train_model, width=20, state='disabled')
        self.train_btn.grid(row=0, column=1, padx=5)
        
        self.predict_btn = ttk.Button(btn_frame, text="3. Πρόβλεψη 72h", 
                                      command=self.generate_forecast, width=20, state='disabled')
        self.predict_btn.grid(row=0, column=2, padx=5)
        
        self.progress = ttk.Progressbar(control_frame, mode='indeterminate')
        self.progress.grid(row=2, column=0, columnspan=4, sticky=(tk.W, tk.E), pady=5)
        
        log_frame = ttk.LabelFrame(main_frame, text="Κατάσταση", padding="10")
        log_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=12, width=50)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        results_frame = ttk.LabelFrame(main_frame, text="Αποτελέσματα & Mode Analysis", padding="10")
        results_frame.grid(row=2, column=1, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5, padx=5)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=12, width=80)
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        plot_frame = ttk.LabelFrame(main_frame, text="Γραφήματα", padding="10")
        plot_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        
        self.fig = Figure(figsize=(14, 8), dpi=100)
        self.canvas = FigureCanvasTkAgg(self.fig, master=plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.columnconfigure(2, weight=1)
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=2)
        
    def log(self, message):
        self.log_text.insert(tk.END, f"{datetime.now().strftime('%H:%M:%S')} - {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def results(self, message):
        self.results_text.insert(tk.END, f"{message}\n")
        self.results_text.see(tk.END)
    
    def fetch_data(self):
        def worker():
            try:
                self.progress.start()
                self.fetch_btn.config(state='disabled')
                
                days = int(self.days_var.get())
                limit = int(self.limit_var.get())
                
                end = datetime.utcnow()
                start = end - timedelta(days=days)
                
                self.log(f"Λήψη WSPR ({days} ημέρες)...")
                self.wspr_data = self.fetch_wspr(start.strftime('%Y-%m-%d %H:%M:%S'), 
                                                 end.strftime('%Y-%m-%d %H:%M:%S'), limit)
                
                if self.wspr_data is not None and not self.wspr_data.empty:
                    self.log(f"✓ {len(self.wspr_data)} WSPR spots")
                    
                    self.log("Λήψη ηλιακών...")
                    self.solar_data = self.fetch_solar()
                    
                    self.log("Λήψη καιρού (Open-Meteo) για Tropo...")
                    self.weather_data = self.fetch_weather()
                    
                    if self.solar_data is not None and not self.solar_data.empty:
                        self.log(f"✓ {len(self.solar_data)} ώρες ηλιακών")
                        self.train_btn.config(state='normal')
                    else:
                        self.log("✗ Σφάλμα ηλιακών")
                else:
                    self.log("✗ Δεν βρέθηκαν WSPR")
                    
            except Exception as e:
                self.log(f"✗ {str(e)}")
            finally:
                self.progress.stop()
                self.fetch_btn.config(state='normal')
        
        threading.Thread(target=worker, daemon=True).start()
    
    def fetch_wspr(self, start, end, limit):
        try:
            # Added WARC bands (10MHz=30m, 18MHz=17m, 24MHz=12m) and 2m (144MHz)
            # WSPR band codes: 3=80m, 7=40m, 10=30m, 14=20m, 18=17m, 21=15m, 24=12m, 28=10m
            # 6m ~ 50MHz, 2m ~ 144MHz
            query = f"""
                SELECT time, tx_sign, tx_lat, tx_lon, rx_sign, rx_lat, rx_lon, snr, frequency, band
                FROM wspr.rx
                WHERE time BETWEEN '{start}' AND '{end}'
                AND (band IN (3, 7, 10, 14, 18, 21, 24, 28) 
                     OR (frequency >= 50 AND frequency <= 54)
                     OR (frequency >= 144 AND frequency <= 146))
                ORDER BY time DESC
                LIMIT {limit}
                FORMAT JSON
            """
            url = "https://db1.wspr.live/?" + urllib.parse.urlencode({"query": query})
            r = requests.get(url, timeout=30)
            r.raise_for_status()
            
            df = pd.DataFrame(r.json()["data"])
            if df.empty:
                return df
            
            df['time'] = pd.to_datetime(df['time'], utc=True)
            for col in ['tx_lat', 'tx_lon', 'rx_lat', 'rx_lon', 'snr', 'frequency']:
                df[col] = pd.to_numeric(df[col], errors='coerce')
            
            def near_greece(lat, lon):
                try:
                    return great_circle((GREECE_LAT, GREECE_LON), (lat, lon)).kilometers <= GREECE_RADIUS_KM
                except:
                    return False
            
            df['greece_tx'] = df.apply(lambda x: near_greece(x['tx_lat'], x['tx_lon']), axis=1)
            df['greece_rx'] = df.apply(lambda x: near_greece(x['rx_lat'], x['rx_lon']), axis=1)
            df = df[df['greece_tx'] | df['greece_rx']]
            
            df.set_index('time', inplace=True)
            return df
        except Exception as e:
            self.log(f"WSPR error: {e}")
            return None
    
    def fetch_solar(self):
        try:
            def load_json(url):
                r = requests.get(url, timeout=10)
                r.raise_for_status()
                raw = r.json()
                df = pd.DataFrame(raw[1:], columns=raw[0])
                t = raw[0][0]
                df[t] = pd.to_datetime(df[t])
                if df[t].dt.tz is None:
                    df[t] = df[t].dt.tz_localize('UTC')
                df.set_index(t, inplace=True)
                for c in df.columns:
                    df[c] = pd.to_numeric(df[c], errors='coerce')
                return df
            
            mag = load_json("https://services.swpc.noaa.gov/products/solar-wind/mag-7-day.json")
            plasma = load_json("https://services.swpc.noaa.gov/products/solar-wind/plasma-7-day.json")
            kp = load_json("https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json")
            
            sw = pd.merge(mag, plasma, left_index=True, right_index=True, how='outer').resample('1H').mean()
            kp = kp.resample('1H').mean()
            full = pd.merge(sw, kp, left_index=True, right_index=True, how='outer')
            full.rename(columns={'bz_gsm': 'bz', 'speed': 'velocity', 'Kp': 'kp'}, inplace=True)
            
            try:
                flux_r = requests.get("https://services.swpc.noaa.gov/products/10cm-flux-30-day.json", timeout=10)
                full['f10.7'] = float(flux_r.json()[-1][2])
            except:
                full['f10.7'] = 150
            
            full = full.fillna(method='ffill').fillna(method='bfill')
            cols = ['bz', 'velocity', 'density', 'temperature', 'kp', 'f10.7']
            for c in cols:
                if c not in full.columns:
                    full[c] = 0
            full = full[cols].fillna({'bz': 0, 'velocity': 400, 'density': 5, 'temperature': 100000, 'kp': 3, 'f10.7': 150})
            return full
        except Exception as e:
            self.log(f"Solar error: {e}")
            return None

    def fetch_weather(self):
        try:
            # Open-Meteo API for Greece (Athens approx)
            # Fetch pressure_msl and temperature at 950hPa/850hPa to detect inversion
            url = "https://api.open-meteo.com/v1/forecast"
            params = {
                "latitude": GREECE_LAT,
                "longitude": GREECE_LON,
                "hourly": "pressure_msl,temperature_950hPa,temperature_850hPa,temperature_2m",
                "timezone": "UTC",
                "past_days": 1 # To match recent history if needed, but we mostly need forecast
            }
            r = requests.get(url, params=params, timeout=10)
            r.raise_for_status()
            data = r.json()
            
            hourly = data['hourly']
            df = pd.DataFrame(hourly)
            df['time'] = pd.to_datetime(df['time']).dt.tz_localize('UTC')
            df.set_index('time', inplace=True)
            
            # Calculate Tropo Index
            # High Pressure (>1020) AND Inversion (Temp 950 > Temp 2m OR Temp 850 > Temp 950)
            df['high_pressure'] = df['pressure_msl'] > 1020
            df['inversion'] = (df['temperature_950hPa'] > df['temperature_2m']) | \
                              (df['temperature_850hPa'] > df['temperature_950hPa'])
            
            df['tropo_index'] = (df['high_pressure'] & df['inversion']).astype(int)
            return df
        except Exception as e:
            self.log(f"Weather error: {e}")
            return None
    
    def train_model(self):
        def worker():
            try:
                self.progress.start()
                self.train_btn.config(state='disabled')
                
                self.log("Επεξεργασία (All Bands)...")
                self.wspr_data['hr'] = self.wspr_data.index.round('1H')
                merged = pd.merge(self.wspr_data.reset_index(), self.solar_data, 
                                left_on='hr', right_index=True, how='left')
                
                # Merge weather if available
                if self.weather_data is not None:
                    merged = pd.merge(merged, self.weather_data[['tropo_index', 'pressure_msl']], 
                                    left_on='hr', right_index=True, how='left')
                    merged['tropo_index'] = merged['tropo_index'].fillna(0)
                    merged['pressure_msl'] = merged['pressure_msl'].fillna(1013)
                else:
                    merged['tropo_index'] = 0
                    merged['pressure_msl'] = 1013

                merged.rename(columns={'time': 'ts'}, inplace=True)
                merged.fillna({'bz': 0, 'velocity': 400, 'density': 5, 'temperature': 100000, 
                             'kp': 3, 'f10.7': 150}, inplace=True)
                
                merged.set_index('ts', inplace=True)
                
                # --- FEATURES ---
                merged['month'] = merged.index.month
                merged['season'] = merged['month'].apply(get_season)
                merged['cross_equator'] = (merged['tx_lat'] * merged['rx_lat'] < 0).astype(int)
                merged['sun_el'] = merged.apply(lambda row: calculate_sun_params(GREECE_LAT, GREECE_LON, row.name), axis=1)
                merged['sun_el_lag'] = merged.apply(lambda row: calculate_sun_params(GREECE_LAT, GREECE_LON, row.name - timedelta(hours=2)), axis=1)
                merged['hour'] = merged.index.hour
                merged['f10_ma'] = merged['f10.7'].rolling(3, min_periods=1).mean()
                merged['kp_ma'] = merged['kp'].rolling(6, min_periods=1).mean()
                
                def calc_dist(row):
                    try:
                        return great_circle((row['tx_lat'], row['tx_lon']), 
                                          (row['rx_lat'], row['rx_lon'])).kilometers
                    except:
                        return 5000
                
                merged['distance'] = merged.apply(calc_dist, axis=1)
                
                # Band flags
                merged['b80'] = (merged['band'] == 3)
                merged['b40'] = (merged['band'] == 7)
                merged['b30'] = (merged['band'] == 10)
                merged['b20'] = (merged['band'] == 14)
                merged['b17'] = (merged['band'] == 18)
                merged['b15'] = (merged['band'] == 21)
                merged['b12'] = (merged['band'] == 24)
                merged['b10'] = (merged['band'] == 28)
                merged['b6'] = (merged['frequency'] >= 50) & (merged['frequency'] <= 54)
                merged['b2'] = (merged['frequency'] >= 144) & (merged['frequency'] <= 146)
                
                feat = merged.dropna()
                self.log(f"Σύνολο: {len(feat)} εγγραφές")
                
                bands_info = [
                    ('80m', 'b80', 3), ('40m', 'b40', 7), ('30m', 'b30', 10),
                    ('20m', 'b20', 14), ('17m', 'b17', 18), ('15m', 'b15', 21),
                    ('12m', 'b12', 24), ('10m', 'b10', 28), ('6m', 'b6', 50),
                    ('2m', 'b2', 144)
                ]
                
                split = int(len(feat) * 0.8)
                X_tr = feat.iloc[:split].drop(columns=['snr', 'hr', 'greece_tx', 'greece_rx', 
                                                       'tx_sign', 'rx_sign', 'band', 'frequency'], errors='ignore')
                y_tr = feat.iloc[:split]['snr']
                X_te = feat.iloc[split:].drop(columns=['snr', 'hr', 'greece_tx', 'greece_rx', 
                                                       'tx_sign', 'rx_sign', 'band', 'frequency'], errors='ignore')
                y_te = feat.iloc[split:]['snr']
                
                self.predictor = {}
                self.feature_names = {}
                self.band_stats = {}
                
                results_msg = "ΕΚΠΑΙΔΕΥΣΗ:\n" + "="*40 + "\n"
                
                for name, col, _ in bands_info:
                    mask_tr = X_tr[col]
                    mask_te = X_te[col]
                    
                    if mask_tr.sum() < 5:
                        continue
                    
                    mean_dist = X_tr.loc[mask_tr, 'distance'].mean()
                    self.band_stats[name] = {'mean_dist': mean_dist}
                    
                    X_band = X_tr[mask_tr]
                    self.feature_names[name] = list(X_band.columns)
                    
                    model = GradientBoostingRegressor(
                        n_estimators=300,
                        learning_rate=0.03,
                        max_depth=4,
                        min_samples_leaf=10,
                        subsample=0.8,
                        random_state=42
                    )
                    model.fit(X_band, y_tr[mask_tr])
                    self.predictor[name] = model
                    
                    importances = model.feature_importances_
                    indices = np.argsort(importances)[::-1]
                    top_features = [X_band.columns[i] for i in indices[:3]]
                    self.log(f"{name} Top: {top_features}")
                    
                    if mask_te.sum() > 0:
                        preds = model.predict(X_te[mask_te])
                        r2 = r2_score(y_te[mask_te], preds)
                        rmse = np.sqrt(mean_squared_error(y_te[mask_te], preds))
                        results_msg += f"\n{name}: R²={r2:.3f}, RMSE={rmse:.2f}dB\n"
                        self.log(f"✓ {name}: R²={r2:.3f}")
                
                self.results_text.delete(1.0, tk.END)
                self.results(results_msg)
                
                if self.predictor:
                    self.predict_btn.config(state='normal')
                    self.log(f"✓ OK! ({len(self.predictor)} bands)")
                else:
                    self.log("✗ Καμία ζώνη")
                    
            except Exception as e:
                import traceback
                self.log(f"✗ {str(e)}")
                self.log(traceback.format_exc())
            finally:
                self.progress.stop()
                self.train_btn.config(state='normal')
        
        threading.Thread(target=worker, daemon=True).start()
    
    def generate_forecast(self):
        def worker():
            try:
                self.progress.start()
                self.predict_btn.config(state='disabled')
                
                self.log("Πρόβλεψη...")
                
                last_solar = self.solar_data.iloc[-1]
                # Fix: Ensure future_times is UTC-aware to match weather_data index
                future_times = pd.date_range(pd.Timestamp.now(tz='UTC'), periods=73, freq='H')[1:]
                
                self.fig.clear()
                forecast_msg = "ΠΡΟΒΛΕΨΗ 72 ΩΡΩΝ & MODE ANALYSIS:\n" + "="*60 + "\n"
                
                # Setup plot grid (3x4 for up to 10 bands)
                rows = 3
                cols = 4
                plot_idx = 1
                
                for band_name in self.predictor.keys():
                    fut = pd.DataFrame(index=future_times)
                    
                    fut['f10.7'] = last_solar.get('f10.7', 150)
                    fut['kp'] = last_solar.get('kp', 3)
                    fut['velocity'] = last_solar.get('velocity', 400)
                    fut['bz'] = last_solar.get('bz', 0)
                    fut['density'] = last_solar.get('density', 5)
                    fut['temperature'] = last_solar.get('temperature', 100000)
                    
                    # Weather forecast for Tropo
                    if self.weather_data is not None:
                        # Reindex weather to future times (nearest)
                        w_fut = self.weather_data.reindex(future_times, method='nearest')
                        fut['tropo_index'] = w_fut['tropo_index'].fillna(0).values
                        fut['pressure_msl'] = w_fut['pressure_msl'].fillna(1013).values
                    else:
                        fut['tropo_index'] = 0
                        fut['pressure_msl'] = 1013
                    
                    fut['f10_ma'] = fut['f10.7']
                    fut['kp_ma'] = fut['kp']
                    
                    fut['sun_el'] = [calculate_sun_params(GREECE_LAT, GREECE_LON, t) for t in future_times]
                    fut['sun_el_lag'] = [calculate_sun_params(GREECE_LAT, GREECE_LON, t - timedelta(hours=2)) for t in future_times]
                    fut['hour'] = fut.index.hour
                    fut['month'] = fut.index.month
                    fut['season'] = fut['month'].apply(get_season)
                    fut['cross_equator'] = 0 
                    
                    mean_dist = self.band_stats[band_name]['mean_dist']
                    fut['distance'] = mean_dist
                    
                    fut['tx_lat'] = GREECE_LAT
                    fut['tx_lon'] = GREECE_LON
                    fut['rx_lat'] = 45.0
                    fut['rx_lon'] = 15.0
                    
                    # Set band flags
                    for b in ['b80', 'b40', 'b30', 'b20', 'b17', 'b15', 'b12', 'b10', 'b6', 'b2']:
                        fut[b] = 0
                    
                    if band_name == '80m': fut['b80'] = 1
                    elif band_name == '40m': fut['b40'] = 1
                    elif band_name == '30m': fut['b30'] = 1
                    elif band_name == '20m': fut['b20'] = 1
                    elif band_name == '17m': fut['b17'] = 1
                    elif band_name == '15m': fut['b15'] = 1
                    elif band_name == '12m': fut['b12'] = 1
                    elif band_name == '10m': fut['b10'] = 1
                    elif band_name == '6m': fut['b6'] = 1
                    elif band_name == '2m': fut['b2'] = 1
                    
                    required = self.feature_names[band_name]
                    for f in required:
                        if f not in fut.columns:
                            fut[f] = 0
                    
                    fut = fut[required]
                    
                    forecast = self.predictor[band_name].predict(fut)
                    avg = np.mean(forecast)
                    
                    # --- MODE ANALYSIS ---
                    modes = []
                    season_idx = fut['season'].iloc[0]
                    season_names = ["Winter", "Equinox", "Summer"]
                    season_str = season_names[season_idx] if season_idx < 3 else "Unknown"
                    
                    if band_name in ['10m', '6m', '2m']:
                        # Check Es
                        if season_idx == 2: # Summer
                            modes.append("Es: High (Summer)")
                        else:
                            modes.append(f"Es: Low ({season_str})")
                        
                        # Check TEP
                        if band_name in ['10m', '6m']:
                            if season_idx == 1: # Equinox
                                modes.append("TEP: Possible (Equinox)")
                            else:
                                modes.append("TEP: Low")
                            
                        # Check Tropo
                        tropo_prob = fut['tropo_index'].mean()
                        if tropo_prob > 0.3:
                            modes.append(f"Tropo: High ({tropo_prob*100:.0f}%)")
                        else:
                            modes.append(f"Tropo: Low ({tropo_prob*100:.0f}%)")
                    else:
                        modes.append("F2 (Normal)")
                        
                    mode_str = ", ".join(modes)
                    
                    forecast_msg += f"\n{band_name} ({mean_dist:.0f}km): {avg:.1f} dB\n"
                    forecast_msg += f"  Modes: {mode_str}\n"
                    
                    if plot_idx <= rows * cols:
                        ax = self.fig.add_subplot(rows, cols, plot_idx)
                        ax.plot(future_times, forecast, 'b-', linewidth=2)
                        ax.axhline(0, color='r', linestyle='--', alpha=0.5)
                        ax.set_title(f'{band_name}', fontweight='bold', fontsize=9)
                        ax.grid(True, alpha=0.3)
                        ax.tick_params(axis='x', rotation=45, labelsize=7)
                        ax.tick_params(axis='y', labelsize=7)
                        plot_idx += 1
                
                self.fig.tight_layout()
                self.canvas.draw()
                
                self.results_text.delete(1.0, tk.END)
                self.results(forecast_msg)
                self.log("✓ Ολοκληρώθηκε!")
                
            except Exception as e:
                import traceback
                self.log(f"✗ {str(e)}")
                self.log(traceback.format_exc())
            finally:
                self.progress.stop()
                self.predict_btn.config(state='normal')
        
        threading.Thread(target=worker, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = PropagationPredictorGUI(root)
    root.mainloop()
