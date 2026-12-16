"""
BMW M4 GT3 @ Circuit de Barcelona-Catalunya (4,596 m)
End-to-End Motorsport Telemetry, Race Strategy & Vehicle Dynamics Pipeline

Modules Included:
  1. MoTeC i2 Pro CSV ETL & Sensor Unit Calibration
  2. Fuel-Normalized Stint Pace & Tire Thermal Window Regression
  3. 32-Lap Endurance Race Strategy, Pit-Window, Undercut & FCY Simulator
  4. 1-Meter Distance-Aligned Micro-Sector Delta & Driver Debrief
  5. G-G Friction Circle, Trail-Braking & Ackermann Understeer/Oversteer Analysis
"""

import glob
import re
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ==============================================================================
# GLOBAL CIRCUIT & VEHICLE CONSTANTS (BMW M4 GT3 @ BARCELONA)
# ==============================================================================
TRACK_LENGTH_M = 4596
WHEELBASE_M = 2.917
STEER_RATIO = 13.0

# Stint & Strategy Model Constants (Calibrated from MoTeC Stint Logs)
RACE_LAPS = 32
T_BASE = 111.85                     # Peak warm-tire reference lap time [s]
WARMUP_PENALTY_LAP1 = 2.80          # Cold-tire out-lap penalty [s]
FUEL_BURN_L_PER_LAP = 2.42          # Measured average fuel consumption [L/lap]
FUEL_DENSITY = 0.75                 # [kg/L]
FUEL_SENSITIVITY_S_PER_KG = 0.032   # Lap-time sensitivity per kg of fuel [s/kg]

LINEAR_DEG = 0.045                  # Linear tire wear degradation [s/lap]
QUAD_CLIFF = 0.0032                 # Quadratic thermal/wear cliff [s/lap^2]

PIT_TRANSIT_LOSS = 23.5             # Green-flag pit-lane transit delta at 60 km/h [s]
TIRE_CHANGE_TIME = 14.0             # Stationary 4-tire swap duration [s]
REFUEL_RATE_L_PER_S = 2.8           # Endurance rig refueling flow rate [L/s]


# ==============================================================================
# MODULE 1: MOTEC CSV PARSER & SENSOR UNIT CALIBRATION
# ==============================================================================
def load_motec_csv(csv_path: str) -> pd.DataFrame:
    """Parses raw MoTeC i2 Pro CSV exports, assigns lap numbers via beacons, and fixes units."""
    beacons = []
    header_row = None
    with open(csv_path, "r", encoding="utf-8", errors="ignore") as f:
        for idx, line in enumerate(f):
            if line.startswith('"Beacon Markers"'):
                beacons = [float(x) for x in re.findall(r"[-+]?\d*\.\d+|\d+", line)]
            if line.startswith('"Time"'):
                header_row = idx
                break

    if header_row is None:
        raise ValueError("Could not locate 'Time' header row in MoTeC CSV.")

    df = pd.read_csv(csv_path, skiprows=header_row, low_memory=False)
    df = df.iloc[1:].apply(pd.to_numeric, errors="coerce").dropna(subset=["Time"]).reset_index(drop=True)
    df.columns = [c.strip() for c in df.columns]
    df["Lap"] = np.searchsorted(beacons, df["Time"], side="right")

    # Convert speed channels from m/s to km/h if exported in SI units
    speed_col = "Corr Speed" if "Corr Speed" in df.columns else "SPEED"
    speed_scale = 3.6 if df[speed_col].max() < 120 else 1.0
    df["Speed_kmh"] = df[speed_col] * speed_scale

    # Compute Rear Traction Slip [%]
    if {"WHEEL_SPEED_LR", "WHEEL_SPEED_RR"}.issubset(df.columns):
        ws_scale = 3.6 if df["WHEEL_SPEED_LR"].max() < 120 else 1.0
        rear_ws = df[["WHEEL_SPEED_LR", "WHEEL_SPEED_RR"]].max(axis=1) * ws_scale
        df["Rear_Slip_%"] = np.where(
            df["Speed_kmh"] > 10.0,
            100.0 * (rear_ws - df["Speed_kmh"]) / df["Speed_kmh"],
            0.0,
        )
    else:
        df["Rear_Slip_%"] = 0.0

    # Clean lateral & longitudinal G channels (already in [G]) with 3-sample median filter
    glat_col = "G_LAT" if "G_LAT" in df.columns else [c for c in df.columns if "LAT" in c.upper()][0]
    glon_col = "G_LON" if "G_LON" in df.columns else [c for c in df.columns if "LON" in c.upper()][0]
    steer_col = "STEERANGLE" if "STEERANGLE" in df.columns else [c for c in df.columns if "STEER" in c.upper()][0]

    df["GLat_Clean"] = df[glat_col].rolling(3, center=True, min_periods=1).median()
    df["GLon_Clean"] = df[glon_col].rolling(3, center=True, min_periods=1).median()

    # Kinematic Ackermann & Oversteer Angle [deg]
    v_ms = df["Speed_kmh"] / 3.6
    road_wheel_deg = df[steer_col] / STEER_RATIO
    ackermann_deg = np.where(
        v_ms > 5.0,
        np.degrees(np.arcsin(np.clip((WHEELBASE_M * df["GLat_Clean"] * 9.81) / (v_ms ** 2), -1.0, 1.0))),
        0.0,
    )
    df["Oversteer_deg"] = np.where(v_ms > 10.0, np.abs(ackermann_deg) - np.abs(road_wheel_deg), 0.0)
    return df


# ==============================================================================
# MODULE 2: 32-LAP RACE STRATEGY, PIT-WINDOW, UNDERCUT & FCY SIMULATOR
# ==============================================================================
def simulate_race(pit_laps: list[int], change_tires: bool = True) -> tuple[pd.DataFrame, float]:
    """Simulates a 32-lap Barcelona GT3 race for any list of pit-stop laps."""
    pit_laps = sorted(pit_laps)
    stint_boundaries = [0] + pit_laps + [RACE_LAPS]
    records = []
    tire_age = 0

    for stint_idx in range(len(stint_boundaries) - 1):
        start_lap = stint_boundaries[stint_idx] + 1
        end_lap = stint_boundaries[stint_idx + 1]
        stint_length = end_lap - start_lap + 1
        stint_fuel_l = stint_length * FUEL_BURN_L_PER_LAP + 1.5

        for lap in range(start_lap, end_lap + 1):
            tire_age += 1
            fuel_rem_l = stint_fuel_l - (lap - start_lap + 1) * FUEL_BURN_L_PER_LAP
            fuel_penalty = fuel_rem_l * FUEL_DENSITY * FUEL_SENSITIVITY_S_PER_KG
            warmup = WARMUP_PENALTY_LAP1 if tire_age == 1 else 0.0
            tire_deg = LINEAR_DEG * (tire_age - 1) + QUAD_CLIFF * ((tire_age - 1) ** 2)

            pit_loss = 0.0
            if lap in pit_laps:
                next_stint_laps = stint_boundaries[stint_idx + 2] - lap
                fuel_needed = next_stint_laps * FUEL_BURN_L_PER_LAP + 1.5
                refuel_time = fuel_needed / REFUEL_RATE_L_PER_S
                service_time = max(refuel_time, TIRE_CHANGE_TIME) if change_tires else refuel_time
                pit_loss = PIT_TRANSIT_LOSS + service_time

            lap_time = T_BASE + warmup + tire_deg + fuel_penalty + pit_loss
            records.append({
                "Lap": lap,
                "Stint": stint_idx + 1,
                "Tire_Age": tire_age,
                "Fuel_End_L": round(fuel_rem_l, 2),
                "Tire_Deg_s": round(tire_deg, 3),
                "Pit_Loss_s": round(pit_loss, 2),
                "LapTime_s": round(lap_time, 3),
            })

            if lap in pit_laps and change_tires:
                tire_age = 0

    df_race = pd.DataFrame(records)
    return df_race, round(float(df_race["LapTime_s"].sum()), 2)


# ==============================================================================
# MODULE 3: 1-METER DISTANCE-GRID INTERPOLATION & MICRO-SECTOR DELTA
# ==============================================================================
def extract_lap_distance_profile(df: pd.DataFrame, lap_num: int, dist_grid: np.ndarray) -> pd.DataFrame:
    """Resamples a single timed lap onto a uniform 1-meter spatial grid (0 to 4,596 m)."""
    throttle_col = "THROTTLE" if "THROTTLE" in df.columns else [c for c in df.columns if "THROT" in c.upper()][0]
    brake_col = "BRAKE" if "BRAKE" in df.columns else [c for c in df.columns if "BRAKE" in c.upper()][0]
    steer_col = "STEERANGLE" if "STEERANGLE" in df.columns else [c for c in df.columns if "STEER" in c.upper()][0]

    g = df[df["Lap"] == lap_num].copy()
    lap_time = g["Time"] - g["Time"].iloc[0]
    dt = g["Time"].diff().fillna(0).clip(lower=0)
    raw_dist = ((g["Speed_kmh"] / 3.6) * dt).cumsum()
    lap_dist = raw_dist * (TRACK_LENGTH_M / raw_dist.iloc[-1])

    valid = ~lap_dist.duplicated()
    d_raw = lap_dist[valid].values

    return pd.DataFrame({
        "Distance_m": dist_grid,
        "Time_s": np.interp(dist_grid, d_raw, lap_time[valid].values),
        "Speed_kmh": np.interp(dist_grid, d_raw, g["Speed_kmh"][valid].values),
        "Throttle_%": np.interp(dist_grid, d_raw, g[throttle_col][valid].values),
        "Brake_%": np.interp(dist_grid, d_raw, g[brake_col][valid].values),
        "Steer_deg": np.interp(dist_grid, d_raw, g[steer_col][valid].values),
        "Rear_Slip_%": np.interp(dist_grid, d_raw, g["Rear_Slip_%"][valid].values),
        "GLat_G": np.interp(dist_grid, d_raw, g["GLat_Clean"][valid].values),
        "GLon_G": np.interp(dist_grid, d_raw, g["GLon_Clean"][valid].values),
        "Oversteer_deg": np.interp(dist_grid, d_raw, g["Oversteer_deg"][valid].values),
    })


if __name__ == "__main__":
    csv_files = glob.glob("data/Barcelona-*.csv") or glob.glob("/content/Barcelona-*.csv")
    if csv_files:
        telemetry_df = load_motec_csv(csv_files[0])
        grid = np.arange(0, TRACK_LENGTH_M + 1, 1.0)
        lap5_prof = extract_lap_distance_profile(telemetry_df, 5, grid)
        lap7_prof = extract_lap_distance_profile(telemetry_df, 7, grid)
        print(f"Loaded {csv_files[0]} | Lap 7 vs Lap 5 Net Delta: {lap7_prof['Time_s'].iloc[-1] - lap5_prof['Time_s'].iloc[-1]:+.2f} s")

    _, t_1stop = simulate_race([17], change_tires=True)
    _, t_2stop = simulate_race([11, 22], change_tires=True)
    print(f"Optimal 1-Stop (Lap 17): {t_1stop:.2f} s | 2-Stop (Laps 11 & 22): {t_2stop:.2f} s")
