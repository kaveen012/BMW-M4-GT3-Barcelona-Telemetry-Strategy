# BMW-M4-GT3-Barcelona-Telemetry-Strategy

BMW M4 GT3 @ Circuit de Barcelona-Catalunya (`4,596 m`) telemetry & race strategy toolkit using **MoTeC i2 Pro** and **Python**: fuel-corrected stint regression, 32-lap pit-window & Full Course Yellow simulation, 200 m micro-sector driver debriefs, G-G traction circle analysis, calibrated dynamic ride height & aero rake modeling, and a 1,000-race Monte Carlo strategy simulator.

---

## 1. Telemetry Analysis & 32-Lap Strategy Overview

<img width="1489" height="1079" alt="image" src="https://github.com/user-attachments/assets/8bce4e53-5e52-4e14-a000-81737b65d570" />

*Fuel-normalized stint pace regression and 32-lap pit-window strategy comparison (1-stop vs. 2-stop, fuel-only, and opportunistic FCY pit stops).*

<img width="1569" height="743" alt="image" src="https://github.com/user-attachments/assets/cfc2b4c9-0bb6-448d-a101-109484432346" />

*1 m distance-grid resampled micro-sector delta comparison (`Lap 7` vs. `Lap 5`, `-0.750 s` net gain) and G-G friction circle traction envelope.*

---

## 2. Bump-Stop Contact, Dynamic Ride Height & Aerodynamic Rake (Lap 7)

<img width="1508" height="1065" alt="image" src="https://github.com/user-attachments/assets/0a2f1ebc-471e-4650-aaf4-61ad95e69a9c" />

*Figure: Dynamic ride height, aerodynamic rake, and speed trace for the BMW M4 GT3 around Circuit de Barcelona-Catalunya (Lap 7, `1:51.45`).*

- **High-Speed Squat (`264 km/h`):** Downforce compresses the rear diffuser more than the front splitter (`+22.89 mm` vs. `+9.35 mm`), flattening rake from `+0.314°` static down to **`-0.167°`** to bleed drag on the main straight.
- **Braking Pitch Transfer:** Under heavy braking (T1, T4, T5, T10 *La Caixa*), front dive and rear lift spike rake to **`+0.609°`**, shifting aero balance forward for turn-in bite.
- **Datum Calibration Note:** Assetto Corsa's `SUS_TRAVEL` is droop-referenced; applying the static standing-compression offset (`+17.45 mm` F / `+20.57 mm` R) calibrates true minimum clearances to **`38.45 mm` front** (brushing the `40.0 mm` limit at peak T1 braking) and **`47.57 mm` rear**.

---

## 3. 1,000-Race Monte Carlo Strategy Simulator (FCY & Uncertainty)

<img width="1248" height="711" alt="image" src="https://github.com/user-attachments/assets/3f4b88ad-86af-4380-b74a-d14bbbc1699e" />

To stress-test the deterministic Module 6 result (`3656.33 s` for a Lap 17 1-stop), 1,000 randomized 32-lap races were simulated with probabilistic FCY deployments (`45%` chance between Laps 10–21; `45.5%` realized), variable linear/quadratic tire degradation, pit-stop execution variance (`±1.2 s`), and per-lap pace noise (`±0.12 s`).

| Strategy | Mean Time | P50 (Median) | P90 (Risk) | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Early 1-Stop (Lap 15)** | `3657.12 s` | `3657.35 s` | `3660.95 s` | `12.3%` |
| **Adaptive 1-Stop (Lap 17 / FCY)** | **`3652.36 s`** | **`3653.91 s`** | **`3659.55 s`** | **`80.7%`** |
| **Late 1-Stop (Lap 19)** | `3657.43 s` | `3657.60 s` | `3661.82 s` | `7.0%` |

- **Bimodal Distribution:** The green adaptive curve splits into two distinct regimes—the **FCY peak (`~3643–3648 s`)** capturing the `-13.00 s` pit transit discount, and the **green-flag peak (`~3656 s`)** executing the optimal Lap 17 stop.
- **Expected Value & Tail Risk:** Adaptive boxing dominates both mean race time (`-4.76 s` vs. Early, `-5.07 s` vs. Late) and worst-case `P90` risk (`3659.55 s`), confirming that **reactive pit-window flexibility** outperforms rigid pre-planned stops under real-world uncertainty.

---

## 4. Multi-Car Traffic, Pit-Exit Rejoin & Dirty-Air Penalty Simulator

To move beyond open-air strategy, a staggered 5-car mid-pack GT3 field (`P4_Pro_AMG` through `P8_Bronze_Lambo`) was modeled on a fuel-adjusted pace scale (`113.50–115.40 s`) to evaluate pit-exit rejoin gaps and dirty-air wake penalties (`+0.35 s/lap` base + speed-delta loss when within `< 2.5 s` of a slower rival).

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

<img width="1247" height="1079" alt="image" src="https://github.com/user-attachments/assets/c6e3df47-ef38-4090-99de-e029a288269b" />

- **Undercut Backfire (`Laps 14–15`):** Boxing early to chase fresh-tire pace drops the car directly into dirty air (`0.30–1.55 s`) behind `P8_Bronze_Lambo`, turning a theoretical undercut into a **`+1.77 s` to `+5.31 s` traffic trap**.
- **Overcut Winner (`Lap 18`):** In open air, `Lap 16` was optimal; with traffic, staying out 2 extra laps lets slower cars cycle through their stops, securing **`10.26 s` of clean air** behind `P4_Pro_AMG` and **`0.00 s` traffic loss** (`-0.43 s` faster than Lap 16, `-5.31 s` faster than Lap 14).
