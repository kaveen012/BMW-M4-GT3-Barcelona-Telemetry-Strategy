# BMW-M4-GT3-Barcelona-Telemetry-Strategy

BMW M4 GT3 @ Circuit de Barcelona-Catalunya (`4,596 m`) telemetry & race strategy toolkit using **MoTeC i2 Pro** and **Python**: fuel-corrected stint regression, 32-lap pit-window & Full Course Yellow simulation, 200 m micro-sector driver debriefs, G-G traction circle analysis, calibrated dynamic ride height & aero rake modeling, a 1,000-race Monte Carlo strategy simulator, multi-car traffic/rejoin modeling, and cross-circuit validation against the **Red Bull Ring** (`4,326 m`).

---

## 1. Telemetry Analysis & 32-Lap Strategy Overview

<img width="1489" height="1079" alt="image" src="https://github.com/user-attachments/assets/8bce4e53-5e52-4e14-a000-81737b65d570" />

*Figure 1: Fuel-normalized stint pace regression and 32-lap pit-window strategy comparison (1-stop vs. 2-stop, fuel-only, and opportunistic FCY pit stops).*

<img width="1569" height="743" alt="image" src="https://github.com/user-attachments/assets/cfc2b4c9-0bb6-448d-a101-109484432346" />

*Figure 2: 1 m distance-grid resampled micro-sector delta comparison (`Lap 7` vs. `Lap 5`, `-0.750 s` net gain) and G-G friction circle traction envelope.*

---

## 2. Bump-Stop Contact, Dynamic Ride Height & Aerodynamic Rake (Lap 7)

<img width="1508" height="1065" alt="image" src="https://github.com/user-attachments/assets/0a2f1ebc-471e-4650-aaf4-61ad95e69a9c" />

*Figure 3: Dynamic ride height, aerodynamic rake, and speed trace for the BMW M4 GT3 around Circuit de Barcelona-Catalunya (Lap 7, `1:51.45`).*

- **High-Speed Squat (`264 km/h`):** Downforce compresses the rear diffuser more than the front splitter (`+22.89 mm` vs. `+9.35 mm`), flattening rake from `+0.314°` static down to **`-0.167°`** to bleed drag on the main straight.
- **Braking Pitch Transfer:** Under heavy braking (T1, T4, T5, T10 *La Caixa*), front dive and rear lift spike rake to **`+0.609°`**, shifting aero balance forward for turn-in bite.
- **Datum Calibration Note:** Assetto Corsa's `SUS_TRAVEL` is droop-referenced; applying the static standing-compression offset (`+17.45 mm` F / `+20.57 mm` R) calibrates true minimum clearances to **`38.45 mm` front** (brushing the `40.0 mm` limit at peak T1 braking) and **`47.57 mm` rear**.

---

## 3. 1,000-Race Monte Carlo Strategy Simulator (FCY & Uncertainty)

To stress-test the deterministic single-car baseline (`3656.33 s` for a Lap 17 1-stop), 1,000 randomized 32-lap races were simulated with probabilistic FCY deployments (`45%` chance between Laps 10–21; `45.5%` realized), variable linear/quadratic tire degradation, pit-stop execution variance (`±1.2 s`), and per-lap pace noise (`±0.12 s`).

<img width="1248" height="711" alt="image" src="https://github.com/user-attachments/assets/3f4b88ad-86af-4380-b74a-d14bbbc1699e" />

*Figure 4: Finish-time probability distributions across 1,000 simulated 32-lap races comparing Early, Adaptive (FCY-reactive), and Late 1-stop strategies.*

| Strategy | Mean Time | P50 (Median) | P90 (Risk) | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Early 1-Stop (Lap 15)** | `3657.12 s` | `3657.35 s` | `3660.95 s` | `12.3%` |
| **Adaptive 1-Stop (Lap 17 / FCY)** | **`3652.36 s`** | **`3653.91 s`** | **`3659.55 s`** | **`80.7%`** |
| **Late 1-Stop (Lap 19)** | `3657.43 s` | `3657.60 s` | `3661.82 s` | `7.0%` |

*Table 1: 1,000-race Monte Carlo summary metrics showing mean pace, median (`P50`), tail risk (`P90`), and win rate.*

- **Bimodal Distribution:** The green adaptive curve splits into two distinct regimes—the **FCY peak (`~3643–3648 s`)** capturing the `-13.00 s` pit transit discount, and the **green-flag peak (`~3656 s`)** executing the optimal Lap 17 stop.
- **Expected Value & Tail Risk:** Adaptive boxing dominates both mean race time (`-4.76 s` vs. Early, `-5.07 s` vs. Late) and worst-case `P90` risk (`3659.55 s`), confirming that **reactive pit-window flexibility** outperforms rigid pre-planned stops under real-world uncertainty.

---

## 4. Multi-Car Traffic, Pit-Exit Rejoin & Dirty-Air Penalty Simulator

To move beyond open-air strategy, a staggered 5-car mid-pack GT3 field (`P4_Pro_AMG` through `P8_Bronze_Lambo`) was modeled on a fuel-adjusted pace scale (`113.50–115.40 s`) to evaluate pit-exit rejoin gaps and dirty-air wake penalties (`+0.35 s/lap` base + speed-delta loss when within `< 2.5 s` of a slower rival).

<img width="1247" height="854" alt="image" src="https://github.com/user-attachments/assets/b138eaeb-e83c-437c-84d5-3720acd42164" />

*Figure 5: Delta to fastest pit window (`Lap 18` baseline = `0.00 s`) showing dirty-air traffic traps on early stops (`Laps 14–15`) vs. clean-air overcut execution.*

| Pit Lap | Total Time | Traffic Loss | Rejoin Gap Ahead | Rejoin Behind | Verdict |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **13** | `3676.54 s` | `+3.54 s` | `2.87 s` | `P8_Bronze_Lambo` | `CLEAN AIR` (late wake) |
| **14** | `3677.59 s` | **`+5.31 s`** | `1.55 s` | `P8_Bronze_Lambo` | **`TRAFFIC TRAP`** |
| **15** | `3673.62 s` | **`+1.77 s`** | `0.30 s` | `P8_Bronze_Lambo` | **`TRAFFIC TRAP`** |
| **16** | `3672.71 s` | `+1.01 s` | `12.44 s` | `P7_Am_Ferrari` | `CLEAN AIR` |
| **17** | `3672.86 s` | `+1.01 s` | `11.85 s` | `P7_Am_Ferrari` | `CLEAN AIR` |
| **18** | **`3672.28 s`** | **`0.00 s`** | `10.26 s` | `P4_Pro_AMG` | **`CLEAN AIR` (WINNER)** |
| **19** | `3673.00 s` | `0.00 s` | `10.97 s` | `P7_Am_Ferrari` | `CLEAN AIR` |
| **20** | `3674.01 s` | `0.00 s` | `10.69 s` | `P7_Am_Ferrari` | `CLEAN AIR` |

*Table 2: Pit-exit rejoin gap and cumulative traffic-loss matrix across candidate stop laps (`Laps 13–20`).*

- **Undercut Backfire (`Laps 14–15`):** Boxing early to chase fresh-tire pace drops the car directly into dirty air (`0.30–1.55 s`) behind `P8_Bronze_Lambo`, turning a theoretical undercut into a **`+1.77 s` to `+5.31 s` traffic trap**.
- **Overcut Winner (`Lap 18`):** In open air, `Lap 16` was optimal; with traffic, staying out 2 extra laps lets slower cars cycle through their stops, securing **`10.26 s` of clean air** behind `P4_Pro_AMG` and **`0.00 s` traffic loss** (`-0.43 s` faster than Lap 16, `-5.31 s` faster than Lap 14).

---

## 5. Cross-Circuit Validation: Barcelona-Catalunya vs. Red Bull Ring

To verify that the MoTeC-to-Python ETL, stint regression, and vehicle dynamics pipeline generalizes beyond a single circuit, a second 20 Hz **Assetto Corsa Competizione** outing was logged with the **BMW M4 GT3** at the **Red Bull Ring** (`4,326 m`, 18 beacon markers / 17 complete laps, `red_bull_ring-bmw_m4_gt3.csv`).

<img width="1919" height="778" alt="image" src="https://github.com/user-attachments/assets/b8e7d309-7252-4715-8b1c-c4bc6994dc2c" />

*Figure 6: Red Bull Ring steady-state pace progression (`L4–L18`, warmup excluded) and normalized stint-slope comparison against Barcelona-Catalunya.*

### Steady-State Stint & Dynamics Comparison

<img width="1799" height="1006" alt="image" src="https://github.com/user-attachments/assets/7fc40f5e-15da-4a49-9c50-aa2ca8089cbb" />

*Figure 7: Fastest lap (`Lap 16`, `93.310 s`) speed trace, longitudinal braking load, and front vs. rear suspension compression at the Red Bull Ring.*

| Metric | Barcelona-Catalunya | Red Bull Ring (`L4–L18`) | Engineering Takeaway |
| :--- | :---: | :---: | :--- |
| **Track Length** | `4,596 m` | `4,326 m` | `-270 m` shorter |
| **Best Clean Lap** | `111.45 s` (`1:51.45`) | **`93.310 s` (`1:33.310`, L16)** | Shorter lap cycle |
| **Mean / Std Dev** | — | `95.04 s` / `0.928 s` | Consistent steady-state stint |
| **Top Speed** | `264.0 km/h` | **`241.2 km/h`** | Shorter uphill straights |
| **Stint Trend Slope** | **`+0.0450 s/lap`** | **`-0.0412 s/lap`** | Opposite regimes (tire-limited vs. fuel-sensitive) |
| **Peak Braking (`G_LON`)** | — | **`-2.60 g`** (unscaled) | Heavy deceleration into T1, T3, T4 |
| **Peak Lateral (`G_LAT`)** | — | **`2.00 g`** (unscaled) | High-grip slick + aero cornering load |
| **Peak Compression (F / R)** | — | `37.00 mm` F / **`51.50 mm` R** | Heavy rear aero squat approaching T3 |
| **Max Brake Pitch (F–R)** | — | **`+18.50 mm`** | Load transfer under `-2.60 g` braking |

*Table 3: Side-by-side circuit, stint-regression, and vehicle dynamics comparison for the BMW M4 GT3 across Barcelona-Catalunya and Red Bull Ring.*

### Key Findings
- **Warmup Filtering Matters:** Raw Laps 2–18 produced a `-0.1326 s/lap` slope due to tire warmup (`97.664 s`, `98.122 s`). Excluding Laps 2–3 stabilized the steady-state trend to **`-0.0412 s/lap`**.
- **Opposite Stint Regimes:** While Barcelona is **tire-limited** (`+0.0450 s/lap` degradation across sweeping corners), Red Bull Ring is **fuel-sensitive** over a 15-lap steady run (`-0.0412 s/lap`)—mass reduction up the climbs outweighed tire wear, yielding the fastest lap late on **Lap 16 (`93.310 s`)**.
- **Unit Calibration Verified:** MoTeC i2 Pro exports `G_LON` and `G_LAT` directly in **`g`** rather than `m/s²`. Removing an initial `/ 9.81` conversion recovered accurate GT3 peak loads (**`-2.60 g` braking**, **`2.00 g` lateral**).


---

## 6. Real-World API Ingestion: 2026 Austrian GP (OpenF1) vs. BMW M4 GT3

To move beyond local sim-racing exports, the pipeline was extended to ingest real-world Formula 1 timing data directly via the **OpenF1 REST API** (`session_key = 11315`, **2026 Austrian Grand Prix**, Spielberg / Red Bull Ring, `2026-06-28`) with zero API keys or login required.

<img width="1779" height="1040" alt="image" src="https://github.com/user-attachments/assets/8d5a7dfe-1479-4e4e-8dd4-340dc615119f" />

*Figure 8: Real-world 2026 Austrian GP winning stint progression for George Russell (#63, Mercedes) across Medium and Hard compounds after pit/outlier filtering.*

<img width="1785" height="892" alt="image" src="https://github.com/user-attachments/assets/21a9cb01-850d-44c3-9755-370d2a55de2b" />

*Figure 9: Normalized delta-to-best-lap comparison at Red Bull Ring pitting 2026 F1 winner George Russell (#63) against the BMW M4 GT3 (ACC, L4–L18).*

| Category / Stint | Compound | Clean Laps | Mean Pace | Best Lap | Slope (`s/lap`) | Regime Takeaway |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **F1 Stint 1 (RUS #63)** | `MEDIUM` | `L2–L18` | `72.430 s` | `71.686 s` | **`+0.0874`** | High thermal wear on heavy fuel |
| **F1 Stint 2 (RUS #63)** | `HARD` | `L21–L42` | `71.869 s` | `71.226 s` | **`+0.0439`** | ~50% lower wear rate vs. Medium |
| **F1 Stint 3 (RUS #63)** | `HARD` | `L45–L70` | `71.183 s` | **`70.683 s`** (L49) | **`+0.0272`** | Lowest wear rate late on low fuel |
| **BMW M4 GT3 (RBR)** | Slick | `L4–L18` | `95.04 s` | `93.310 s` (L16) | **`-0.0412`** | Fuel-sensitive (mass loss > wear) |
| **BMW M4 GT3 (Barcelona)** | Slick | `L4–L18` | — | `111.45 s` | **`+0.0450`** | Tire-limited across sweeping corners |

*Table 4: Cross-category stint regression comparison at Red Bull Ring (`4,326 m`) alongside the Barcelona-Catalunya GT3 baseline (`4,596 m`).*

### Key Findings
- **68.9% Degradation Drop:** Russell's wear slope dropped from **`+0.0874 s/lap`** on heavy-fuel Mediums (Stint 1) down to **`+0.0272 s/lap`** on low-fuel Hards (Stint 3), setting the overall best lap (`70.683 s`) on **Lap 49**.
- **F1 vs. GT3 Physics Contrast:** On the exact same **`4,326 m`** Spielberg layout, the F1 car operates firmly in a **thermal-degradation regime**, whereas the BMW M4 GT3 over a shorter 15-lap steady run runs **fuel-sensitive (`-0.0412 s/lap`)** with a **`+75.8 km/h`** speed-trap gap (`317 km/h` F1 NOR #1 reference vs. `241.2 km/h` GT3).

---

## 7. Relational Data Engineering: SQLite Multi-Circuit Stint Database

To replace scattered CSVs across circuits and racing categories, all cleaned stint summaries from **Modules 1–13** were unified into a lightweight relational **SQLite** database (`motorsport_telemetry.db`) and queried directly via SQL (`pandas.read_sql_query`).

Notebook: [`Motorsport_SQLite_DB.ipynb`](Motorsport_SQLite_DB.ipynb)

<img width="1699" height="780" alt="image" src="https://github.com/user-attachments/assets/88fb7a12-828a-4b06-b9d0-02b69daeceab" />


*Figure 10: Degradation slope comparison generated directly from SQLite query output across Red Bull Ring (F1 & GT3) and Barcelona-Catalunya (GT3).*

### Database Schema & Analytical Queries
- **Unified Schema (`stint_summaries`):** Stores circuit metadata, track length (`m`), category (`F1` / `GT3`), driver/vehicle, compound, clean lap range, mean pace, best lap, top speed, linear slope (`s/lap`), peak braking/lateral `g`, regime classification, and data source (`ACC MoTeC 20 Hz` vs. `OpenF1 API`).
- **Query 1 (Global Ranking):** Sorts all five stints by degradation slope from highest thermal wear (`+0.0874 s/lap`, F1 Medium Stint 1) down to fuel-sensitive (`-0.0412 s/lap`, GT3 Red Bull Ring).
- **Query 2 (Red Bull Ring Aggregation):** Groups by category to summarize F1 (`3 stints`, fastest `70.683 s`, avg slope **`+0.0528 s/lap`**) vs. GT3 (`1 stint`, fastest `93.310 s`, avg slope **`-0.0412 s/lap`**).
- **Query 3 (Regime Filter):** Isolates all tire-limited stints (`slope_s_per_lap > 0`).


---

## 8. Signal Conditioning: Zero-Phase Butterworth Filtering (20 Hz MoTeC)

Raw `20 Hz` MoTeC i2 Pro exports contain high-frequency kerb spikes and sensor chatter on top of real braking, pitch-transfer, and aero-load waveforms. In this module, a **4th-order low-pass Butterworth filter** designed in second-order sections (`output="sos"`) was applied forward-backward with **`sosfiltfilt`** (effective 8th-order, **zero phase shift**) to the fastest Red Bull Ring lap (**L15: `93.250 s`**, `1,866` samples, Nyquist limit **`10.00 Hz`**).

Notebook: [`Signal_Conditioning_Butterworth.ipynb`](Signal_Conditioning_Butterworth.ipynb)

<img width="1859" height="1076" alt="image" src="https://github.com/user-attachments/assets/e3cc5b31-fa3c-4ac1-b559-381ee2f367f9" />


*Figure 11: Peak braking zoom comparing raw `20 Hz` `G_LON` against zero-phase Butterworth cutoffs (`1.5 Hz`, `2.0 Hz`, `4.0 Hz`) alongside raw vs. `2.0 Hz` filtered front/rear suspension compression.*

| Filter Setting | Peak Braking (`g`) | Peak Time (`s`) | Shift vs. Raw | Peak Retained | RMS Removed (`g`) | Best Use Case |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Raw `G_LON` (20 Hz)** | **`-2.600 g`** | `t = 5.45 s` (T1) | — | `100.0%` | — | Max G-G bounds & single-sample spike audits |
| **`fc = 1.5 Hz`** | `-2.241 g` | `t = 5.70 s` (T1) | `+0.359 g` (`13.8%` cut) | `86.2%` | `0.1116 g` | Steady-state aero & body-mode ride heights |
| **`fc = 2.0 Hz`** | `-2.191 g` | `t = 5.65 s` (T1) | `+0.409 g` (`15.7%` cut) | `84.3%` | `0.1014 g` | Visual overlays, braking shape & pitch transfer |
| **`fc = 4.0 Hz`** | **`-2.413 g`** | `t = 24.05 s` (T3) | `+0.187 g` (`7.2%` cut) | `92.8%` | `0.0756 g` | Preserving brake hits, ABS cycling & transients |

*Table 5: Zero-phase 4th-order Butterworth (`sosfiltfilt`) sweep on `red_bull_ring-bmw_m4_gt3.csv` (`G_LON` unscaled in `[g]`).*

### Key Findings
- **Turn 1 vs. Turn 3 Peak Migration:** At Turn 1 (`t = 5.45 s`), a sharp rebound bounce splits the raw `-2.600 g` braking spike, causing heavier smoothing (`1.5–2.0 Hz`) to settle slightly later (`5.65–5.70 s`). At **`fc = 4.0 Hz`**, the lap's minimum shifts to Turn 3 (`t = 24.05 s`, **`-2.413 g`**), retaining **`92.8%`** of peak stopping force.
- **Practical GT3 Filtering Rule:** Never use one cutoff for every question—use **raw or `4.0 Hz`** for peak braking `g` and ABS audits, and **`2.0 Hz`** for clean pitch, aero rake, and driver comparison plots.

---

## 9. Interactive Pit-Wall Dashboard (`Plotly` + Standalone HTML)

Static figures are useful for reports, while real pit-wall work requires synchronized zooming, channel toggling, and unified hover inspection across an entire lap. This module builds an interactive 3-panel **`Plotly`** telemetry dashboard for the **BMW M4 GT3** at **Red Bull Ring** (**L15: `93.250 s`**, `20 Hz` MoTeC i2 Pro) applying the **Module 15** zero-phase Butterworth rules (`4.0 Hz` for braking peaks, `2.0 Hz` for visuals/suspension) and exports a standalone browser-ready HTML file (`red_bull_ring_pitwall_dashboard.html`).

Notebook: [`Interactive_PitWall_Dashboard.ipynb`](Interactive_PitWall_Dashboard.ipynb)

<img width="1919" height="1040" alt="image" src="https://github.com/user-attachments/assets/eca4bf29-b248-4b5e-bf43-93d0c70014e6" />

*Figure 12: Interactive 3-panel Plotly pit-wall dashboard showing synchronized Speed (`km/h`), Raw vs. Butterworth-filtered `G_LON` (`g`), and Front vs. Rear Suspension Compression (`mm`, `2.0 Hz`) with a lap-scrubbing range slider.*

### Key Engineering & UX Features
- **Unit Verification (`m/s` → `km/h`):** Added an automatic unit guard (`* 3.6` when `max < 120`) to convert MoTeC `SPEED` exports from `m/s` to `km/h`, aligning straight-line peaks (`~241.2 km/h`) and the Turn 3 hairpin minimum (`~65–72 km/h`).
- **Synchronized Multi-Panel Controls:** `shared_xaxes=True`, `hovermode="x unified"`, clickable legend trace toggling (`Raw`, `4.0 Hz`, `2.0 Hz`), vertical corner markers (`T1 Raw -2.60 g`, `T3 4.0 Hz -2.41 g`), and a bottom lap-scrubbing `rangeslider`.
- **Portable HTML Export:** Saved via `fig.write_html("red_bull_ring_pitwall_dashboard.html", include_plotlyjs="cdn")` so anyone can inspect the lap in a browser with no Python setup.

---

## 10. Spatial Telemetry: Interactive Track Map & Dead-Reckoning Reconstruction

To move from 1D time-series plots to true spatial race-engineering analysis, this module maps **BMW M4 GT3** speed (`km/h`) and longitudinal acceleration (`G_LON`, `2.0 Hz` zero-phase filtered) directly onto the **Red Bull Ring** circuit layout (**L15: `93.250 s`**, `20 Hz` MoTeC i2 Pro) using **`Plotly`** and exports a standalone browser-ready HTML map (`red_bull_ring_track_map.html`).

Notebook: [`Module17_Track_Map_Telemetry_Overlay.ipynb`](Module17_Track_Map_Telemetry_Overlay.ipynb)

<img width="1912" height="707" alt="image" src="https://github.com/user-attachments/assets/0c5a1636-88ca-4488-948a-336e91bbb1e3" />

*Figure 13: Reconstructed Red Bull Ring track map with linear drift closure, colored by Speed (`km/h`, left) and zero-phase `2.0 Hz` `G_LON` (`g`, right).*

### Key Technical Features
- **Automatic Coordinate Pipeline:** Detects native GPS (`GPS_LATITUDE` / `GPS_LONGITUDE`) or local `POS_X` / `POS_Y` channels first; when absent, automatically reconstructs track geometry via **dead-reckoning** (`yaw_rate = (g_lat * 9.81) / max(v, 5.0)` integrated alongside `SPEED`).
- **Linear Loop-Closure Fix:** Removes accumulated `20 Hz` sensor/elevation drift across `93.25 s` so the final corner snaps cleanly back into Start/Finish (`S/F` at `0, 0`).
- **Spatial Insights & Scaling:** Locks axis proportions (`scaleratio=1`) and applies automatic `m/s` → `km/h` conversion (`* 3.6`), highlighting **`~235–240 km/h`** straights, the **`~65–72 km/h`** Turn 3 uphill hairpin, and **`-2.0` to `-2.4 g`** braking entries transitioning smoothly into green throttle exits.


---

## 11. Cross-Circuit Telemetry Comparison (Red Bull Ring vs. Barcelona-Catalunya)

Because lap durations differ significantly (`93.250 s` vs. `111.450 s`), this module normalizes both **BMW M4 GT3** fastest laps onto a shared **`0%–100%` cumulative lap-distance grid** (`1,000` interpolated points) to compare speed profiles, braking duty cycles, and lateral cornering stress directly using **`Plotly`** (`cross_circuit_rbr_vs_barcelona.html`).

Notebook: [`Cross_Circuit_Comparison.ipynb`](Cross_Circuit_Comparison.ipynb)

<img width="1919" height="983" alt="image" src="https://github.com/user-attachments/assets/d8c8bdd2-4e03-457c-87b1-d8edcb25ebc8" />

*Figure 14: Distance-normalized 3-panel comparison of Speed (`km/h`), Longitudinal G (`G_LON`, `2.0 Hz`), and Absolute Lateral G (`|G_LAT|`, `2.0 Hz`) for the BMW M4 GT3 at Red Bull Ring (`L15`, blue) vs. Barcelona-Catalunya (`L7`, red).*

| Metric | Red Bull Ring (`L15`) | Barcelona-Catalunya (`L7`) | Delta / Takeaway |
| :--- | :---: | :---: | :--- |
| **Lap Time** | `93.250 s` | `111.450 s` | Barcelona is `+18.200 s` longer |
| **Estimated Length** | `4,286 m` | `4,594 m` | `+308 m` longer lap |
| **Mean Speed** | `165.4 km/h` | `148.3 km/h` | Red Bull Ring is `+17.1 km/h` faster on average |
| **Top Speed** | `241.2 km/h` | `262.8 km/h` | Barcelona's main straight hits `+21.6 km/h` higher |
| **Min Speed** | `61.2 km/h` | `57.6 km/h` | Similar slow-corner minimums |
| **Braking % (`G_LON < -0.5 g`)** | `14.5%` | `14.7%` | Nearly identical stopping duty cycle |
| **Cornering % (`|G_LAT| > 0.8 g`)** | **`37.0%`** | **`52.3%`** | Barcelona spends **`+15.3%` more lap distance** under high lateral load |
| **Peak Brake (Raw)** | **`-2.60 g`** | `-2.05 g` | Red Bull Ring hits `+0.55 g` harder at initial brake application |
| **Peak Lat G (`2.0 Hz`)** | `2.11 g` | `2.13 g` | Essentially identical peak mechanical/aero grip |

*Table 6: Cross-circuit BMW M4 GT3 telemetry metrics normalized from 20 Hz MoTeC i2 Pro exports (`SPEED` auto-converted from `m/s` to `km/h`).*

### Key Engineering Findings
- **Red Bull Ring = Power & Stop-and-Go:** Three straight climbs (`235–241 km/h`) separated by heavy straight-line braking (`-2.60 g` peak raw), with only `37.0%` of the lap above `0.8 g` lateral load—favoring lower drag, braking stability, and longitudinal traction.
- **Barcelona-Catalunya = Sustained Aero & Tire Stress:** Higher main-straight speed (`262.8 km/h`), yet `52.3%` of the lap sits above `0.8 g` sideways with extended `~2.0 g` plateaus (`20–30%` and `80–90%` lap distance)—explaining why Barcelona stints are tire-degradation limited (`+0.0450 s/lap`) compared to the shorter fuel-sensitive Red Bull Ring run (`-0.0412 s/lap`).

---

## 12. Stint Consistency & Micro-Sector Variability Analytics

Single-lap peak pace matters in qualifying, while repeatable stint pace wins endurance races. This module analyzes **18 valid flying laps** of the **BMW M4 GT3** at **Red Bull Ring** (`20 Hz` MoTeC i2 Pro), isolates outlier laps using a **`1.5 × IQR`** fence, tracks stint trend with a **3-lap rolling mean**, and splits every lap into three equal-distance micro-sectors (**`S1: 0–33%`**, **`S2: 33–67%`**, **`S3: 67–100%`**) in **`Plotly`** (`red_bull_ring_consistency_sectors.html`).

Notebook: [`Consistency_Sector_Variability.ipynb`](Consistency_Sector_Variability.ipynb)

<img width="1912" height="960" alt="image" src="https://github.com/user-attachments/assets/d0b1cb93-d19e-4ddb-ac3a-7eea65f111eb" />


*Figure 15: Interactive 2-panel dashboard showing stint lap-time consistency with outlier isolation and 3-lap rolling mean (top) alongside normalized micro-sector delta box plots (bottom).*

| Metric | Value | Engineering Takeaway |
| :--- | :---: | :--- |
| **Valid Flying Laps** | `18` (`17` clean / `1` outlier) | Lap 18 (`~102.9 s`) isolated above `98.469 s` upper fence |
| **Actual Best Lap** | `93.250 s` (`L15`) | Clean peak pace late in the stint |
| **Theoretical Best** | **`92.897 s`** | **`-0.353 s` potential gain** left on the table |
| **Clean Mean ± Std** | `95.326 s ± 1.293 s` | Steady improvement after L1–L2 warmup |
| **Clean IQR** | `1.538 s` | Middle 50% of laps sit within a `1.54 s` window |

| Micro-Sector | Best | Mean | Std Dev (`σ`) | Avg. Loss vs. Own Best |
| :--- | :---: | :---: | :---: | :---: |
| **`S1` (`0–33%`)** | `29.563 s` | `30.292 s` | **`0.440 s`** | `+0.729 s` (most consistent) |
| **`S2` (`33–67%`)** | `32.750 s` | `33.547 s` | **`0.581 s`** | `+0.797 s` (widest variance; max `+2.039 s`) |
| **`S3` (`67–100%`)** | `30.584 s` | `31.487 s` | `0.526 s` | `+0.903 s` (largest average gap) |

*Table 7: Red Bull Ring stint consistency and equal-distance micro-sector breakdown (clean laps only).*

### Key Engineering Finding
- **`S1` is locked in (`σ = 0.440 s`), while `S2` and `S3` hold the pace:** Tightening repeatability through the mid-lap technical section (`S2`, `σ = 0.581 s`) and reducing average loss in the final flowing corners (`S3`, `+0.903 s`) unlocks the **`-0.353 s`** theoretical gain down into the **`92.8 s`** bracket without any setup change.

---

## 13. ML Lap-Time Prediction & Feature Importance (`scikit-learn`)

This module transitions from descriptive telemetry into **predictive modeling** using **17 clean flying laps** of the **BMW M4 GT3** at **Red Bull Ring** (outlier `L18` excluded via `1.5 × IQR`). Two models—a regularized linear baseline (**`Ridge Regression`** with `StandardScaler`) and a non-linear ensemble (**`Random Forest Regressor`**)—are evaluated via **Leave-One-Out Cross-Validation (`LOOCV`)** across 6 per-lap telemetry features (`Lap`, `Mean_Speed_kmh`, `Braking_Pct`, `Cornering_Pct`, `Peak_Brake_g`, `Peak_Lat_g`), with interactive results exported via **`Plotly`** (`red_bull_ring_ml_lap_time_prediction.html`).

Notebook: [`ML_Lap_Time_Prediction.ipynb`](ML_Lap_Time_Prediction.ipynb)

<img width="1919" height="971" alt="image" src="https://github.com/user-attachments/assets/de95624c-beb3-44da-a232-772522371f75" />


*Figure 16: Actual vs. LOOCV-predicted lap times for Ridge Regression and Random Forest (top) alongside Random Forest feature importances (bottom).*

| Model | MAE (s) | RMSE (s) | Takeaway |
| :--- | :---: | :---: | :--- |
| **Ridge Regression (Linear)** | **`0.175 s`** | **`0.208 s`** | Tracks every swing including L1–L2 warmup and L15 peak pace (`93.250 s`) |
| **Random Forest (Non-Linear)** | `0.432 s` | `0.560 s` | Struggles to extrapolate the extreme slow (`L2`) and fast (`L15`) laps |

| Feature | Importance | Engineering Interpretation |
| :--- | :---: | :--- |
| **`Mean_Speed_kmh`** | **`73.8%`** | Dominant driver over a fixed track distance |
| **`Lap`** | **`8.4%`** | Stint progression (warmup, fuel burn-off vs. tire wear) |
| **`Peak_Brake_g`** | **`8.0%`** | Braking aggression/confidence into Turn 1 & Turn 3 |
| **`Cornering_Pct`** | `3.5%` | Minor lap-to-lap variation |
| **`Braking_Pct`** | `3.2%` | Minor lap-to-lap variation |
| **`Peak_Lat_g`** | `3.0%` | Consistent peak lateral grip across the stint |

*Table 8: Module 20 LOOCV model evaluation and Random Forest feature importances (BMW M4 GT3 @ Red Bull Ring).*

### Key Data-Science Lesson
- **Why Ridge beat Random Forest on `17` laps:** Tree-based ensembles average their training leaves and typically cannot extrapolate beyond observed extremes on small sample sizes, pulling predictions for `L2` and `L15` toward the `~95 s` center. Because `Mean_Speed_kmh` maps smoothly to lap time over a fixed circuit length, **`Ridge Regression`** stays tightly locked to the actual trace with just **`0.175 s` MAE**.

---

## 14. Pit-Window & Undercut/Overcut Simulator

This module connects measured tire degradation slopes (`+0.045 s/lap` at Barcelona-Catalunya vs. `+0.018 s/lap` at Red Bull Ring) directly to pit-wall strategy over a **30-lap race**. It sweeps every possible single-stop pit lap (`L6–L24`), accounts for fuel burn-off (`-0.025 s/lap`), pit-lane loss (`25.0 s`), cold-tire warmup penalty (`+0.90 s`), and a non-linear wear cliff beyond `15` laps, and evaluates undercut/overcut net rejoin gaps in **`Plotly`** (`pit_window_undercut_simulator.html`).

Notebook: [`Pit_Window_Undercut_Simulator.ipynb`](Pit_Window_Undercut_Simulator.ipynb)

<img width="1912" height="980" alt="image" src="https://github.com/user-attachments/assets/43e48399-bb48-495a-9cdb-020eb93b1783" />


*Figure 17: Interactive 2-panel strategy dashboard showing the total race-time delta curve vs. pit lap (optimal window centered on `L15`) and the undercut/overcut net gap against a leader pitting late on `L19` from `+0.50 s` behind.*

### Verified Strategy Findings (`Barcelona-Catalunya (High Deg)`)
- **Optimal Single-Stop Window:** **`L15`** (`3369.47 s` total race time).
- **Symmetric Baseline (Leader Pits Optimally on `L15`, `+1.50 s` Behind):** Because both cars share identical degradation rates and the leader stops on the optimal lap, moving away from `L15` in either direction loses time symmetrically (`+0.045 s` at `±1` lap up to `+0.888 s` at `±4` laps).
- **Active Undercut Window (Leader Pits Late on `L19`, `+0.50 s` Behind):** Stopping earlier unlocks three green **`AHEAD (PASS)`** undercut laps: **`L15` (`~-0.39 s`)**, **`L16` (`~-0.34 s`)**, and **`L17` (`~-0.19 s`)**, while overcutting past `L19` (`L20–L23`) pushes the gap past **`+4.1 s`**.


---

## 15. Monte Carlo Race Strategy Simulation

Real races rarely follow a deterministic curve. This module stress-tests single-stop pit strategies (`L10–L21`) across **1,000 randomized 30-lap races per lap** (`12,000` simulated races total) at **Barcelona-Catalunya** (`+0.045 s/lap` tire degradation), injecting Gaussian lap-time noise (`±0.45 s`), pit-stop execution jitter (`25.0 s ± 0.8 s`), and a **`35%` Safety Car / FCY probability** (`~11.0 s` discounted pit loss when pitting opportunistically within `±2` laps).

Notebook: [`Monte_Carlo_Race_Strategy.ipynb`](Monte_Carlo_Race_Strategy.ipynb)

<img width="1918" height="982" alt="image" src="https://github.com/user-attachments/assets/7fe190be-d942-4ae3-999d-b76e19413d49" />


*Figure 18: Interactive 2-panel Monte Carlo dashboard showing mean race-time delta with `P10–P90` uncertainty band (top) and the bimodal race-time distribution comparing `L17` (best mean), early `L10`, and late `L21` (bottom).*

| Planned Pit | Mean Time (s) | Δ vs. Best Mean (s) | Std Dev (s) | P10 Fast (s) | P90 Slow (s) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`L10`** | `3387.62 s` | `+3.07 s` | `23.00 s` | `3368.37 s` | `3422.19 s` |
| **`L15`** | `3385.87 s` | `+1.32 s` | `22.77 s` | `3366.80 s` | `3420.64 s` |
| **`L16`** | `3385.21 s` | `+0.67 s` | `22.57 s` | `3366.97 s` | `3420.46 s` |
| **`L17` (Best)** | **`3384.54 s`** | **`0.00 s`** | **`22.26 s`** | **`3366.74 s`** | **`3420.63 s`** |
| **`L18`** | `3386.78 s` | `+2.23 s` | `22.94 s` | `3367.23 s` | `3421.08 s` |
| **`L20`** | `3388.92 s` | `+4.37 s` | `22.88 s` | `3368.53 s` | `3421.78 s` |
| **`L21`** | `3386.61 s` | `+2.07 s` | `21.90 s` | `3368.97 s` | `3422.21 s` |

*Table 9: Monte Carlo summary statistics across 1,000 simulated 30-lap races per planned pit lap (`SC Prob = 35%`).*

### Key Engineering Findings
- **Safety Car Shifts the Optimum from `L15` to `L17`:** Under deterministic green-flag conditions (Module 21), `L15` was fastest (`3369.47 s`). Once a **`35%` Safety Car probability** is introduced, planning **`L17`** (`3384.54 s` mean) keeps the pit window open longer for a discounted `~11.0 s` yellow-flag stop.
- **Bimodal Distribution:** Clean green-flag races cluster around **`~3370 s`**, Safety Car races shift right to **`~3420 s`** (driving the wide `P10–P90` band), and opportunistic stops inside the `±2`-lap window form a smaller middle cluster around **`~3405 s`**.


---

## 16. Automated Telemetry Report Pipeline

Rather than repeating manual header parsing, unit checks, filtering, and plotting for each new track export, this module packages the entire workflow into a single reusable Python function: **`analyze_motec_session(csv_path, circuit_name)`**. It parses MoTeC `Beacon Markers`, applies an automatic `m/s → km/h` (`× 3.6`) unit guard, filters `G_LAT` with a zero-phase `2.0 Hz` Butterworth filter (`sosfiltfilt`), isolates outliers via `1.5 × IQR`, computes `S1–S3` Theoretical Best lap time, and exports both a standalone **2-panel `Plotly` HTML report** and a **clean lap-level CSV**.

Notebook: [`Automated_Telemetry_Pipeline.ipynb`](Automated_Telemetry_Pipeline.ipynb)

<img width="1916" height="958" alt="image" src="https://github.com/user-attachments/assets/837a2def-04bc-431f-ae39-4342d25c0d01" />

*Figure 19: Automated 2-panel telemetry report showing stint pace and `1.5 × IQR` outlier isolation (top) alongside best-lap (`L15`) speed and `2.0 Hz` lateral G vs. distance (bottom).*

| Metric | Value | Takeaway |
| :--- | :---: | :--- |
| **Valid / Clean / Outliers** | `18` / `17` / `1` | `L18` isolated automatically via `1.5 × IQR` |
| **Best Lap (`L15`)** | `93.25 s` | Clean peak pace late in the stint |
| **Theoretical Best** | **`92.897 s`** | **`0.353 s` potential gain** remaining |
| **Clean Mean ± Std** | `95.326 s ± 1.293 s` | Repeatable stint pace after warmup |
| **Top Speed** | `241.2 km/h` | Hit on the back straight into Turn 4 |
| **Peak Brake / Peak Lat G** | `-2.75 g` / `2.65 g` | Strong braking and high-speed cornering grip |
| **Avg Braking / Cornering %** | `14.8%` / `37.4%` | Time spent below `-0.5 g` lon / above `0.8 g` lat |

*Table 10: Automated session summary generated directly by `analyze_motec_session()` on `red_bull_ring-bmw_m4_gt3.csv`.*

### Exported Deliverables
- **`red_bull_ring_bmw_m4_gt3_auto_report.html`** — standalone interactive 2-panel report.
- **`red_bull_ring_bmw_m4_gt3_clean_laps.csv`** — clean lap-level dataset ready for downstream SQLite or ML pipelines.

---

## 17. Capstone Telemetry & Race Strategy Dashboard (Modules 1–25)

This capstone brings the entire motorsport engineering workflow—raw MoTeC signal filtering (`2.0 Hz`), `1.5 × IQR` outlier isolation, relational **SQLite** queries (`telemetry_hub.db`), **Monte Carlo** race simulation (`1,000` sims/lap with `35%` Safety Car probability), and deterministic **undercut/overcut** strategy—into one standalone, interactive **4-panel `Plotly` dashboard**.

Notebook: [`Capstone_Dashboard.ipynb`](Module25_Capstone_Dashboard.ipynb)  
Interactive Artifact: [`bmw_m4_gt3_capstone_dashboard.html`](bmw_m4_gt3_capstone_dashboard.html)

<img width="1919" height="1028" alt="image" src="https://github.com/user-attachments/assets/8c099143-864d-44fb-ba77-9fd9b275924e" />

*Figure 20: 4-panel Capstone Dashboard uniting stint consistency & Theoretical Best (top-left), multi-circuit SQLite speed profile (top-right), Monte Carlo strategy optimization under Safety Car risk (bottom-left), and undercut/overcut net rejoin gap vs. a late-pitting leader (bottom-right).*

| Panel | Data Source | Key Engineering Finding |
| :--- | :--- | :--- |
| **1. Stint Pace & Outliers** | Red Bull Ring (`L1–L18`) | `17` clean laps, `L18` (`~102.9 s`) isolated via `1.5 × IQR`; Best **`L15` (`93.25 s`)** vs. Theoretical Best **`92.897 s`** (`-0.353 s` remaining) |
| **2. Multi-Circuit Speed Profile** | SQLite Hub (`telemetry_hub.db`) | Red Bull Ring (`165.4 km/h` avg / `241.2 km/h` top) vs. Barcelona-Catalunya (`150.7 km/h` avg / `246.8 km/h` top) |
| **3. Monte Carlo Strategy** | `1,000` sims/lap, `35%` SC Prob | Optimal mean pit lap shifted from **`L15` → `L17`** (`3384.54 s` mean \| `P10–P90`: `3366.74–3420.63 s`) |
| **4. Undercut / Overcut Delta** | 30-Lap Sim (`Leader Pits L19`) | From `+0.50 s` behind, pitting **`L15–L17`** flips the gap green (`~-0.39 s` at `L15`); overcutting past `L19` costs **`+4.1 s+`** |

*Table 11: Executive summary of verified findings displayed across the 4-panel Capstone Dashboard.*

### Core Engineering Rules Established
- **Signal Filtering & Units:** Zero-phase `2.0 Hz` Butterworth low-pass (`sosfiltfilt`) on `G_LAT`; automatic `m/s → km/h` (`× 3.6`) guard whenever `max(SPEED) < 120`.
- **Small-Stint ML Baseline:** Regularized linear regression (`Ridge`, `0.175 s` MAE via LOOCV) outperforms `Random Forest` (`0.432 s` MAE) on small 17-lap stints where `Mean_Speed_kmh` drives `73.8%` of variance.
- **Automation & Storage:** Single-function ingestion via `analyze_motec_session()` paired with a normalized 3-table SQLite database (`circuits`, `sessions`, `laps`) for repeatable multi-circuit reporting.

---

## 18. Multi-Stop Race Strategy Optimizer (1-Stop vs. 2-Stop vs. 3-Stop)

Extending single-stop pit-window analysis into endurance racing, this module simulates a **60-lap GT3 race at Barcelona-Catalunya** (`+0.045 s/lap` baseline deg, quadratic tire cliff after `L15`, `-0.020 s/lap` fuel burn-off, `+0.90 s` cold-tire out-lap penalty, and `25.0 s` baseline pit loss). It compares `1-Stop (L30)`, `2-Stop (L20, L40)`, and `3-Stop (L15, L30, L45)` while sweeping pit-lane time loss from **`18 s` to `32 s`** to map strategy crossovers.

Notebook: [`Multi_Stop_Strategy_Optimizer.ipynb`](Multi_Stop_Strategy_Optimizer.ipynb)  
Interactive Artifact: [`multi_stop_strategy_optimizer.html`](multi_stop_strategy_optimizer.html)

<img width="1914" height="599" alt="image" src="https://github.com/user-attachments/assets/44cfb89e-862c-4470-a82d-fc069f1e4c13" />

*Figure 21: 2-panel multi-stop strategy optimizer showing lap-by-lap pace profiles excluding pit-in spikes (left) and strategy crossover sensitivity vs. green-flag pit-lane loss from 18 s to 32 s (right).*

| Strategy | Pit Laps | Total Pit Loss | Key Engineering Finding |
| :--- | :---: | :---: | :--- |
| **1-Stop** | `L30` | `25.0 s` | `30`-lap stints push tires well past the `L15` cliff (`~111.5 s` → `114.0 s+`); finishes **`~10.9 s`** behind the 2-Stop |
| **2-Stop (Optimal)** | `L20, L40` | `50.0 s` | Keeps stints at `20` laps, dodging the steep cliff and staying fastest across the entire `18–32 s` pit-loss sweep |
| **3-Stop** | `L15, L30, L45` | `75.0 s` | Fresh tires all race, but pays `25.0 s` extra pit loss vs. 2-Stop; finishes **`~18.1 s`** behind the 2-Stop |

*Table 12: 60-lap endurance strategy comparison at Barcelona-Catalunya (`25.0 s` baseline pit-lane loss).*

### Crossover Sensitivity Takeaways
- **1-Stop vs. 3-Stop Crossover (`~21.4 s` pit loss):** Below `~21.4 s` (short pit lane or VSC/FCY discount), the 3-Stop beats the 1-Stop; above `~21.4 s`, the 1-Stop pulls ahead.
- **2-Stop Dominance:** Even at `32.0 s` green-flag pit loss, the 1-Stop only narrows the gap down to `~3.9 s` behind the 2-Stop.

---

## 19. Fuel-Corrected Lap Time & Tyre Degradation Regression

Raw stint lap times hide true tyre wear because fuel burn-off continuously makes the car lighter and faster (`2.0 kg/lap × 0.030 s/kg = 0.060 s/lap`). This module normalizes a **20-lap GT3 stint** (`60 kg` starting fuel down to `22 kg` on `L20`) to a **`0 kg` fuel baseline** and compares raw vs. fuel-corrected linear regression slopes.

Notebook: [`Fuel_Correction_Tyre_Deg.ipynb`](Fuel_Correction_Tyre_Deg.ipynb)  
Interactive Artifact: [`fuel_corrected_tyre_deg.html`](fuel_corrected_tyre_deg.html)

<img width="1915" height="601" alt="image" src="https://github.com/user-attachments/assets/71e4cdb6-8085-44ac-9218-05347d959975" />


*Figure 22: 2-panel fuel-correction dashboard contrasting raw lap-time trend (`+0.021 s/lap`) against fuel-corrected tyre degradation (`+0.081 s/lap`) on the left, and the fuel time penalty removed per lap (`1.80 s` on L1 down to `0.66 s` on L20) on the right.*

| Metric | Value | Engineering Interpretation |
| :--- | :---: | :--- |
| **Raw Degradation Slope** | `+0.021 s/lap` | Deceptively flat (`~112.1 s` → `~112.5 s`) because fuel burn-off masks rubber wear |
| **Fuel-Corrected Slope (0 kg)** | `+0.081 s/lap` | True tyre degradation rate—nearly **4× steeper** than raw data suggested |
| **Hidden Tyre Wear Revealed** | `+0.060 s/lap` | Matches exact physics sanity check: `2.0 kg/lap × 0.030 s/kg = 0.060 s/lap` |

*Table 13: Raw vs. fuel-corrected tyre degradation regression across a 20-lap BMW M4 GT3 stint.*

### Core Sanity Check
- **Formula:** `Fuel_Corrected_s = Raw_Lap_s - (FUEL_SENSITIVITY × Fuel_Remaining_kg)`
- **Verification:** `0.081 - 0.021 = +0.060 s/lap`, matching `2.0 kg/lap × 0.030 s/kg` exactly.

---

## 20. Safety Car, VSC/FCY & Green-Flag Pit-Window Simulator

Because cars on track slow down under caution while the pit-lane speed limit stays constant, pitting during a **VSC/FCY** or **Safety Car** period is dramatically cheaper than pitting under a **Green Flag**. This module compares effective pit-lane time losses at **Barcelona-Catalunya** (`25.0 s` Green Flag vs. `15.0 s` VSC/FCY vs. `11.0 s` Safety Car) and maps the break-even starting-gap limits for jumping a rival who stays out.

Notebook: [`SC_VSC_Pit_Window_Simulator.ipynb`](SC_VSC_Pit_Window_Simulator.ipynb)  
Interactive Artifact: [`sc_vsc_pit_window_simulator.html`](sc_vsc_pit_window_simulator.html)

<img width="1916" height="607" alt="image" src="https://github.com/user-attachments/assets/fba1f913-d714-4761-8e89-7e203459e1a7" />

*Figure 23: 2-panel caution pit-window simulator showing effective pit-lane time loss by track state (left) and net rejoin gap vs. starting gap behind a rival who pits later under Green Flag (right).*

| Track State | Effective Pit Loss | Discount vs. Green | Break-Even Gap Limit |
| :--- | :---: | :---: | :---: |
| **Green Flag** | `25.0 s` | `0.0 s` | `N/A (Baseline)` |
| **VSC / FCY** | `15.0 s` | **`10.0 s` (~40%)** | **`10.0 s` behind rival** |
| **Safety Car** | `11.0 s` | **`14.0 s` (~56%)** | **`14.0 s` behind rival** |

*Table 14: Effective pit-lane time loss and break-even jump windows across race states (`BMW M4 GT3 @ Barcelona-Catalunya`).*

### Pit-Wall Rule of Thumb & Sanity Check
- **Formula:** `Break-Even Gap = Green Pit Loss - Caution Pit Loss`
- **VSC / FCY:** `25.0 - 15.0 = 10.0 s` (starting `+2.50 s` behind nets **`-7.50 s`**, or `7.50 s` ahead after both stops).
- **Safety Car:** `25.0 - 11.0 = 14.0 s` (starting `+2.50 s` behind nets **`-11.50 s`**, or `11.50 s` ahead after both stops).

---

---

## 21. Lift-and-Coast & Fuel-Saving Strategy Optimizer

In endurance racing, stretching a stint by just 1–2 laps can delete an entire pit stop. This module evaluates **4 Lift-and-Coast (LiCo) fuel-saving modes** (`0%`, `5%`, `10%`, and `15%`) against a **`32-lap` target stint** on a **`60 kg` tank** (`2.00 kg/lap` full-push burn rate, `25.0 s` splash-and-dash penalty).

Notebook: [`Fuel_Saving_Lift_and_Coast.ipynb`](Fuel_Saving_Lift_and_Coast.ipynb)  
Interactive Artifact: [`fuel_saving_lico_optimizer.html`](fuel_saving_lico_optimizer.html)

<img width="1919" height="607" alt="image" src="https://github.com/user-attachments/assets/63097bff-f6ca-4cfc-9b4d-9b6a85621aea" />

*Figure 24: 2-panel Lift-and-Coast fuel-saving optimizer showing max stint length per 60 kg tank vs. the 32-lap target (left) and stacked net time penalty combining LiCo pace loss and any extra splash-and-dash pit stop (right).*

| Mode | Burn Rate | Max Laps | Makes 32 Laps? | LiCo Cost | Extra Pit | Net Penalty |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **0% Save (Full Push)** | `2.00 kg/lap` | `30.0` | `NO` | `0.00 s` | `25.00 s` | `25.00 s` |
| **5% Save (Light LiCo)** | `1.90 kg/lap` | `31.6` | `NO` | `4.48 s` | `25.00 s` | `29.48 s` |
| **10% Save (Med LiCo — Optimal)** | `1.80 kg/lap` | `33.3` | **`YES`** | `9.60 s` | **`0.00 s`** | **`9.60 s`** |
| **15% Save (Heavy LiCo)** | `1.70 kg/lap` | `35.3` | `YES` | `17.60 s` | `0.00 s` | `17.60 s` |

*Table 15: Comparison of fuel-saving modes across a 32-lap target stint on a 60 kg tank.*

- **The "Worst of Both Worlds" Trap (`5%` Save):** Still falls `0.4` laps short, forcing you to pay both the LiCo pace cost (`4.48 s`) and the splash-and-dash stop (`25.00 s`) for **`29.48 s`** total.
- **Optimal Sweet Spot (`10%` Save):** Clears `32` laps comfortably (`33.3` max) and saves **`15.40 s`** vs. Full Push (`25.00 - 9.60`).

---

## 22. End-to-End Pit-Wall Strategy Engine (Module 30 Finale)

This finale brings **Modules 26–29** together into one unified **60-lap GT3 race simulator** combining fuel-corrected tyre degradation (`+0.081 s/lap`), `60 kg` fuel load (`0.030 s/kg`), quadratic tyre cliff (`L16+`), caution pit-loss discounts (`25.0 s` Green / `15.0 s` VSC / `11.0 s` SC), and Lift-and-Coast fuel saving.

Notebook: [`Pit_Wall_Strategy_Engine.ipynb`](Pit_Wall_Strategy_Engine.ipynb)  
Interactive Artifact: [`pit_wall_strategy_engine_module30.html`](pit_wall_strategy_engine_module30.html)

<img width="1915" height="621" alt="image" src="https://github.com/user-attachments/assets/19c731ff-3d2e-4123-a649-63af3fb6263e" />

*Figure 25: Module 30 finale dashboard ranking total race time delta vs. the green-flag 2-Stop baseline (left) and cumulative gap curves across all 60 laps (right).*

| Rank | Strategy | Stops | Stop 1 State | LiCo Save | Total Time | Δ vs. Best | Δ vs. Green 2-Stop |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **2-Stop + L20 SC Discount** | `2` | `SC` | `0%` | `6770.19 s` | `0.00 s` | **`-14.00 s`** |
| **2** | **2-Stop + L20 VSC Discount** | `2` | `VSC` | `0%` | `6774.19 s` | `+4.00 s` | **`-10.00 s`** |
| **3** | **1-Stop Full Push (Green)** | `1` | `Green` | `0%` | `6780.55 s` | `+10.36 s` | **`-3.64 s`** |
| **4** | **2-Stop Optimal (Green)** | `2` | `Green` | `0%` | `6784.19 s` | `+14.00 s` | `0.00 s` |
| **5** | **1-Stop + 10% LiCo (L32 Stretch)** | `1` | `Green` | `10%` | `6804.96 s` | `+34.77 s` | `+20.77 s` |
| **6** | **3-Stop Sprint (Green)** | `3` | `Green` | `0%` | `6806.52 s` | `+36.33 s` | `+22.33 s` |

*Table 16: Integrated 60-lap race strategy rankings from the Module 30 Pit-Wall Strategy Engine.*

### Core Verification & Takeaways
- **Exact Caution Discounts:** `6784.19 - 6770.19 = 14.00 s` (SC: `25.0 - 11.0`) and `6784.19 - 6774.19 = 10.00 s` (VSC: `25.0 - 15.0`).
- **Fuel Saving Only When Necessary:** Running `10%` LiCo without needing to delete a splash-and-dash stop loses **`+24.41 s`** vs. `1-Stop Full Push` (`6804.96 - 6780.55`).
