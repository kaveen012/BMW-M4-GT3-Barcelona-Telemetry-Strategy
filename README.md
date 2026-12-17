# BMW-M4-GT3-Barcelona-Telemetry-Strategy

BMW M4 GT3 @ Barcelona (4,596 m) telemetry &amp; race strategy toolkit using MoTeC i2 Pro and Python: fuel-corrected stint regression, 32-lap pit-window &amp; Full Course Yellow simulation, 200 m micro-sector driver debriefs, and G-G traction circle analysis.

<img width="1489" height="1079" alt="image" src="https://github.com/user-attachments/assets/8bce4e53-5e52-4e14-a000-81737b65d570" />
<img width="1569" height="743" alt="image" src="https://github.com/user-attachments/assets/cfc2b4c9-0bb6-448d-a101-109484432346" />


## Bump-Stop Contact, Dynamic Ride Height & Aerodynamic Rake (Lap 7)

<img width="1508" height="1065" alt="image" src="https://github.com/user-attachments/assets/0a2f1ebc-471e-4650-aaf4-61ad95e69a9c" />

*Figure: Dynamic ride height, aerodynamic rake, and speed trace for the BMW M4 GT3 around Circuit de Barcelona-Catalunya (Lap 7, `1:51.45`).*
- **High-Speed Squat (`264 km/h`):** Downforce compresses the rear diffuser more than the front splitter, flattening rake from `+0.314°` static down to `-0.167°` to bleed drag on the main straight.
- **Braking Pitch Transfer:** Under heavy braking (T1, T4, T5, T10 *La Caixa*), front dive and rear lift spike rake to **`+0.609°`**, shifting aero balance forward for turn-in bite.
- **Datum Calibration Note:** Assetto Corsa's `SUS_TRAVEL` is droop-referenced; applying the static standing-compression offset (`+17.45 mm` F / `+20.57 mm` R) calibrates true minimum clearances to **`38.45 mm` front** (brushing the `40.0 mm` limit at peak T1 braking) and **`47.57 mm` rear**.


## 1,000-Race Monte Carlo Strategy Simulator (FCY & Uncertainty)

To stress-test the deterministic Module 6 result (`3656.33 s` for a Lap 17 1-stop), 1,000 randomized 32-lap races were simulated with probabilistic FCY deployments (`45%` chance between Laps 10–21; `45.5%` realized), variable linear/quadratic tire degradation, pit-stop execution variance (`±1.2 s`), and per-lap pace noise (`±0.12 s`).

| Strategy | Mean Time | P50 (Median) | P90 (Risk) | Win Rate |
| :--- | :---: | :---: | :---: | :---: |
| **Early 1-Stop (Lap 15)** | `3657.12 s` | `3657.35 s` | `3660.95 s` | `12.3%` |
| **Adaptive 1-Stop (Lap 17 / FCY)** | **`3652.36 s`** | **`3653.91 s`** | **`3659.55 s`** | **`80.7%`** |
| **Late 1-Stop (Lap 19)** | `3657.43 s` | `3657.60 s` | `3661.82 s` | `7.0%` |

- **Bimodal Distribution:** The green adaptive curve splits into two distinct regimes—the **FCY peak (`~3643–3648 s`)** capturing the `-13.00 s` pit transit discount, and the **green-flag peak (`~3656 s`)** executing the optimal Lap 17 stop.
- **Expected Value & Tail Risk:** Adaptive boxing dominates both mean race time (`-4.76 s` vs. Early, `-5.07 s` vs. Late) and worst-case `P90` risk (`3659.55 s`), confirming that **reactive pit-window flexibility** outperforms rigid pre-planned stops under real-world uncertainty.

<img width="1248" height="711" alt="image" src="https://github.com/user-attachments/assets/3f4b88ad-86af-4380-b74a-d14bbbc1699e" />
