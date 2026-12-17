# BMW-M4-GT3-Barcelona-Telemetry-Strategy
BMW M4 GT3 @ Barcelona (4,596 m) telemetry &amp; race strategy toolkit using MoTeC i2 Pro and Python: fuel-corrected stint regression, 32-lap pit-window &amp; Full Course Yellow simulation, 200 m micro-sector driver debriefs, and G-G traction circle analysis.
<img width="1489" height="1079" alt="image" src="https://github.com/user-attachments/assets/8bce4e53-5e52-4e14-a000-81737b65d570" />
<img width="1569" height="743" alt="image" src="https://github.com/user-attachments/assets/cfc2b4c9-0bb6-448d-a101-109484432346" />

<img width="1508" height="1065" alt="image" src="https://github.com/user-attachments/assets/0a2f1ebc-471e-4650-aaf4-61ad95e69a9c" />

*Figure: Dynamic ride height, aerodynamic rake, and speed trace for the BMW M4 GT3 around Circuit de Barcelona-Catalunya (Lap 7, `1:51.45`).*
- **High-Speed Squat (`264 km/h`):** Downforce compresses the rear diffuser more than the front splitter, flattening rake from `+0.314°` static down to `-0.167°` to bleed drag on the main straight.
- **Braking Pitch Transfer:** Under heavy braking (T1, T4, T5, T10 *La Caixa*), front dive and rear lift spike rake to **`+0.609°`**, shifting aero balance forward for turn-in bite.
- **Datum Calibration Note:** Assetto Corsa's `SUS_TRAVEL` is droop-referenced; applying the static standing-compression offset (`+17.45 mm` F / `+20.57 mm` R) calibrates true minimum clearances to **`38.45 mm` front** (brushing the `40.0 mm` limit at peak T1 braking) and **`47.57 mm` rear**.
