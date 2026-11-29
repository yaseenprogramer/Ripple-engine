"""
RippleEngine — Live API fetchers (Open-Meteo, GDELT, yfinance) + Auto Early-Warning Radar.
"""

from __future__ import annotations

import pandas as pd
import requests
import streamlit as st

from data import TICKER_WATCHLIST

try:
    import yfinance as yf
except ImportError:
    yf = None


@st.cache_data(ttl=900)
def fetch_tn_weather() -> dict:
    """Pulls live Chennai weather + 7-day forecast rain from Open-Meteo (free, no key)."""
    fallback = {
        "temp_c": 31.2,
        "rain_mm": 0.0,
        "rain_7d_mm": 18.0,
        "source": "Cached Baseline (Offline Fallback)",
    }
    try:
        url = (
            "https://api.open-meteo.com/v1/forecast"
            "?latitude=13.0827&longitude=80.2707"
            "&current=temperature_2m,precipitation"
            "&daily=precipitation_sum&timezone=Asia%2FKolkata"
        )
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        payload = resp.json()
        current = payload.get("current", {})
        daily_rain = payload.get("daily", {}).get("precipitation_sum", [])
        rain_7d = round(sum(x for x in daily_rain[:7] if x is not None), 1) if daily_rain else fallback["rain_7d_mm"]
        return {
            "temp_c": current.get("temperature_2m", fallback["temp_c"]),
            "rain_mm": current.get("precipitation", fallback["rain_mm"]),
            "rain_7d_mm": rain_7d,
            "source": "Live (Open-Meteo API)",
        }
    except Exception:
        return fallback


@st.cache_data(ttl=900)
def fetch_gdelt_tension() -> dict:
    """Pulls live global shipping/conflict article volume from GDELT (free, no key)."""
    fallback = {"articles": 42, "status": "Elevated", "source": "Cached Baseline (Offline Fallback)"}
    try:
        url = (
            "https://api.gdeltproject.org/api/v2/doc/doc"
            "?query=(%22Strait%20of%20Hormuz%22%20OR%20%22Red%20Sea%22%20OR%20%22supply%20chain%22)%20India"
            "&mode=ArtList&maxrecords=25&format=json"
        )
        resp = requests.get(url, timeout=6)
        resp.raise_for_status()
        articles = resp.json().get("articles", [])
        count = len(articles)
        status = "High Alert" if count >= 20 else ("Moderate" if count >= 10 else "Normal")
        return {"articles": count, "status": status, "source": "Live (GDELT Project API)"}
    except Exception:
        return fallback


@st.cache_data(ttl=900)
def fetch_brent_crude_trend() -> dict:
    """Checks 5-day Brent Crude movement as an early inflation/LPG warning signal."""
    fallback = {"price_usd": 74.5, "change_5d_pct": 2.8, "source": "Cached Baseline"}
    if yf is None:
        return fallback
    try:
        hist = yf.Ticker("BZ=F").history(period="7d")
        if len(hist) >= 2:
            start_p = float(hist["Close"].iloc[0])
            end_p = float(hist["Close"].iloc[-1])
            pct = ((end_p - start_p) / start_p) * 100.0
            return {
                "price_usd": round(end_p, 2),
                "change_5d_pct": round(pct, 2),
                "source": "Live (Brent Crude BZ=F)",
            }
    except Exception:
        pass
    return fallback


@st.cache_data(ttl=900)
def fetch_market_snapshot() -> tuple[pd.DataFrame, str]:
    """Pulls latest NSE prices via yfinance with clean offline fallback."""
    fallback_rows = [
        {"Asset": "Nifty 50", "Price (INR)": 24150.0, "1D Change %": -0.42},
        {"Asset": "IndiGo (Aviation)", "Price (INR)": 4280.0, "1D Change %": -1.35},
        {"Asset": "Asian Paints", "Price (INR)": 2490.0, "1D Change %": -0.90},
        {"Asset": "ONGC (Oil)", "Price (INR)": 258.0, "1D Change %": 1.45},
        {"Asset": "Gold ETF", "Price (INR)": 64.2, "1D Change %": 0.85},
        {"Asset": "TCS (IT)", "Price (INR)": 4120.0, "1D Change %": 0.55},
        {"Asset": "HAL (Defense)", "Price (INR)": 4350.0, "1D Change %": 1.10},
    ]
    if yf is None:
        return pd.DataFrame(fallback_rows), "Cached Baseline (yfinance not installed)"

    rows = []
    try:
        for label, symbol in TICKER_WATCHLIST.items():
            hist = yf.Ticker(symbol).history(period="5d")
            if len(hist) >= 2:
                prev_close = float(hist["Close"].iloc[-2])
                last_close = float(hist["Close"].iloc[-1])
                pct = ((last_close - prev_close) / prev_close) * 100.0
                rows.append(
                    {
                        "Asset": label,
                        "Price (INR)": round(last_close, 2),
                        "1D Change %": round(pct, 2),
                    }
                )
        if rows:
            return pd.DataFrame(rows), "Live / Latest NSE Close (yfinance)"
    except Exception:
        pass
    return pd.DataFrame(fallback_rows), "Cached Baseline (Offline Fallback)"


def detect_early_warnings(weather: dict, gdelt: dict, crude: dict) -> list[dict]:
    """
    Combines live signals to flag upcoming risks automatically (probability, not crystal-ball certainty).
    """
    warnings = []

    # 1. Geopolitical & Maritime Escalation Signal
    art_count = gdelt.get("articles", 0)
    if art_count >= 20:
        geo_level = ("HIGH", "badge-high")
        geo_msg = f"GDELT detected {art_count} active shipping/conflict signals—elevated risk of freight or oil disruption."
    elif art_count >= 10:
        geo_level = ("MODERATE", "badge-moderate")
        geo_msg = f"GDELT logged {art_count} corridor tension signals—watch Red Sea & Hormuz transit updates."
    else:
        geo_level = ("LOW", "badge-low")
        geo_msg = f"Corridor news volume is calm ({art_count} signals)."
    warnings.append(
        {
            "title": "Geopolitical & Maritime Radar",
            "level": geo_level[0],
            "badge_class": geo_level[1],
            "detail": geo_msg,
        }
    )

    # 2. Crude & LPG Inflation Tremor
    crude_pct = crude.get("change_5d_pct", 0.0)
    crude_price = crude.get("price_usd", 74.5)
    if crude_pct >= 4.0 or crude_price >= 85.0:
        oil_level = ("HIGH", "badge-high")
        oil_msg = f"Brent Crude at ${crude_price} ({crude_pct:+.1f}% 5D)—upcoming pressure on Aviation, Paints & commercial LPG."
    elif crude_pct >= 1.5:
        oil_level = ("MODERATE", "badge-moderate")
        oil_msg = f"Brent Crude creeping up (${crude_price}, {crude_pct:+.1f}% 5D)—monitor OMC & transport margins."
    else:
        oil_level = ("LOW", "badge-low")
        oil_msg = f"Crude oil stable at ${crude_price} ({crude_pct:+.1f}% 5D)—low immediate LPG shock."
    warnings.append(
        {
            "title": "Energy & LPG Inflation Radar",
            "level": oil_level[0],
            "badge_class": oil_level[1],
            "detail": oil_msg,
        }
    )

    # 3. Tamil Nadu Weather & Crop Stress Signal
    rain_7d = weather.get("rain_7d_mm", 0.0)
    temp_c = weather.get("temp_c", 30.0)
    if rain_7d < 5.0 and temp_c >= 34.0:
        wx_level = ("HIGH", "badge-high")
        wx_msg = f"TN heat ({temp_c}°C) with only {rain_7d} mm 7-day forecast rain—rising power-grid & reservoir stress."
    elif rain_7d < 12.0:
        wx_level = ("MODERATE", "badge-moderate")
        wx_msg = f"Dry 7-day TN outlook ({rain_7d} mm rain, {temp_c}°C)—watch Cauvery/Mettur inflow & vegetable prices."
    else:
        wx_level = ("LOW", "badge-low")
        wx_msg = f"Healthy 7-day TN rainfall outlook ({rain_7d} mm, {temp_c}°C)."
    warnings.append(
        {
            "title": "Tamil Nadu Climate & Crop Radar",
            "level": wx_level[0],
            "badge_class": wx_level[1],
            "detail": wx_msg,
        }
    )

    return warnings