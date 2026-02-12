# 🚦 Smart City Light Network

An intelligent infrastructure project that automates urban street lighting using real-time ambient light sensing and predictive energy analytics.

## 🚀 Features
- **Adaptive Dimming:** Uses PWM logic to adjust brightness based on ambient light and time.
- **Sustainability Analytics:** Calculates CO2 emission savings and electricity cost reduction.
- **Remote Over-ride:** Web-based dashboard to manually control city grids.
- **Fail-Safe Mode:** Automatically reverts to LDR-only control if WiFi connection is lost.

## ⚙️ Engineering Logic
- **Hardware:** ESP32 interprets 12-bit ADC signals from an LDR sensor to determine "Lux" levels.
- **Software:** Python calculates energy savings using the formula:
  $$Savings = (P_{max} - P_{dimmed}) \times Hours \times Rate$$
