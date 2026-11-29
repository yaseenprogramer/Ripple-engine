# RippleEngine

**Global Shocks. Indian Foresight. Street-Level Alerts.**

RippleEngine is an early-warning crisis, inflation, and market-exposure simulator for India with a high-resolution deep dive into Tamil Nadu.

## Repository Structure

```text
RippleEngine/
├── app.py              # Main Streamlit + Plotly glassmorphism dashboard
├── data.py             # Crisis scenarios, state/hub coordinates, Nifty sector weights
├── live_feeds.py       # Live Open-Meteo, GDELT, Brent Crude & yfinance fetchers + Auto Early-Warning Radar
├── style.css           # Separate customizable glassmorphism, animations & hover-reactive CSS
├── requirements.txt    # Python dependencies
└── README.md           # Project setup and usage guide
```

## Customizing the Theme

Open `style.css` and edit the `:root` variables at the top (`--bg-gradient-1`, `--glass-bg`, `--accent-cyan`, `--blur-strength`, etc.) to restyle the glass cards, animations, and hover glow anytime without touching Python code.

## Quick Start

1. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate        # macOS / Linux
   # venv\Scripts\Activate.ps1     # Windows PowerShell
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run RippleEngine**
   ```bash
   streamlit run app.py
   ```

## Disclaimer

RippleEngine is a supply-chain and sector-sensitivity simulation built for early-warning analysis and hackathon demonstration—not financial advice.