## Qasim Calculator (Calculator+)

A scientific calculator app built with Python and the Kivy framework, packaged as a native
Android APK using Buildozer and python-for-android.

### Features
- Scientific calculator with DEG / RAD / GRAD, memory, nCr / nPr and editable expressions
- Calculation history
- Unit converters: Length, Area, Volume, Mass, Time, Speed, Temperature, Density, Energy, Angle, Fuel, Data
- BMI calculator
- Swipe navigation between tabs
- Custom-drawn icons and animated screen transitions

### New in v1.1
- Rebuilt app with a safe expression parser (no `eval`)
- Swipe between tabs
- Long conversion results fit on screen
- New app icon
- Number system, Pressure and Power converters from the earlier version are not included

### Built with
- Python 3.14
- Kivy
- Buildozer / python-for-android (develop branch)

### Running locally
    pip install kivy
    python main.py

### Building the APK
    buildozer -v android debug

### Roadmap
- [ ] Number system, Pressure and Power converters
- [ ] Currency conversion (live rates)
