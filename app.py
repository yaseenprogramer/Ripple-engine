"""
RippleEngine — Upgraded Glassmorphism & Auto Early-Warning Dashboard
Run with: streamlit run app.py
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from data import CRISIS_SCENARIOS, INDIA_STATE_COORDS, TN_HUB_COORDS
from live_feeds import (
    detect_early_warnings,
    fetch_brent_crude_trend,
    fetch_gdelt_tension,
    fetch_market_snapshot,
    fetch_tn_weather,
)

st.set_page_config(
    page_title="RippleEngine | India & Tamil Nadu Crisis Predictor",
    page_icon="🌊",
    layout="wide",
)

# Load external customizable CSS
css_path = Path(__file__).parent / "style.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# Hero Glass Banner
st.markdown(
    """
    <div class="hero-banner">
        <h1 class="hero-title">🌊 RippleEngine</h1>
        <p class="hero-subtitle">
            Global Shocks &rarr; Indian State Supply-Chain Cascade &rarr; Tamil Nadu Street-Level Alerts &rarr; Nifty Sector Exposure
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

weather = fetch_tn_weather()
gdelt = fetch_gdelt_tension()
crude = fetch_brent_crude_trend()
market_df, market_source = fetch_market_snapshot()
early_warnings = detect_early_warnings(weather, gdelt, crude)

# Top Live Telemetry Strip
m1, m2, m3, m4 = st.columns(4)
m1.metric("Global Corridor Tension", gdelt["status"], f"{gdelt['articles']} GDELT signals")
m2.metric("Chennai Temp / 7D Rain", f"{weather['temp_c']} °C", f"{weather['rain_7d_mm']} mm forecast")
m3.metric("Brent Crude (5D)", f"${crude['price_usd']}", f"{crude['change_5d_pct']:+.2f}%")
nifty_row = market_df[market_df["Asset"] == "Nifty 50"].iloc[0]
m4.metric("Nifty 50 Snapshot", f"{nifty_row['Price (INR)']:,.2f}", f"{nifty_row['1D Change %']:+.2f}%")

# Auto Early-Warning Radar Section (Hover-reactive Glass Cards)
st.subheader("📡 Auto Early-Warning Radar (Live Tremor Detection)")
r_cols = st.columns(3)
for idx, item in enumerate(early_warnings):
    with r_cols[idx]:
        st.markdown(
            f"""
            <div class="radar-card">
                <div class="radar-badge {item['badge_class']}">
                    <span class="live-dot"></span> {item['level']} RISK
                </div>
                <h4 style="margin: 0 0 0.4rem 0; color: #f8fafc;">{item['title']}</h4>
                <p style="margin: 0; font-size: 0.88rem; color: #cbd5e1; line-height: 1.45;">
                    {item['detail']}
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# Sidebar Controls
with st.sidebar:
    st.header("Crisis Simulation Controls")
    selected_crisis = st.selectbox("Select Global / Climate Trigger", list(CRISIS_SCENARIOS.keys()))
    severity = st.slider("Shock Severity (%)", min_value=20, max_value=100, value=75, step=5)
    zoom_view = st.radio("Map Zoom Level", ["Zoom 1: All India (States)", "Zoom 2: Tamil Nadu (Deep Dive)"])
    st.info(
        f"**Telemetry Sources:**\n"
        f"- Weather: {weather['source']}\n"
        f"- News: {gdelt['source']}\n"
        f"- Crude: {crude['source']}\n"
        f"- Market: {market_source}"
    )

scenario = CRISIS_SCENARIOS[selected_crisis]
st.warning(f"**Active Scenario ({severity}% Severity):** {scenario['summary']}")

# Main Two-Column Workspace
left_col, right_col = st.columns([1.25, 1.0])

with left_col:
    if zoom_view.startswith("Zoom 1"):
        st.subheader("🇮🇳 India State-by-State Shock Exposure")
        state_rows = []
        for state, weight in scenario["india_weights"].items():
            lat, lon = INDIA_STATE_COORDS[state]
            risk = round(weight * severity, 1)
            state_rows.append({"State": state, "Risk Score": risk, "lat": lat, "lon": lon})
        state_df = pd.DataFrame(state_rows).sort_values("Risk Score", ascending=False)

        fig_india = px.scatter_geo(
            state_df,
            lat="lat",
            lon="lon",
            size="Risk Score",
            color="Risk Score",
            hover_name="State",
            color_continuous_scale="YlOrRd",
            range_color=[0, 100],
            projection="natural earth",
        )
        fig_india.update_geos(
            center={"lat": 22.0, "lon": 79.0},
            projection_scale=4.2,
            showland=True,
            landcolor="rgba(30, 41, 59, 0.85)",
            bgcolor="rgba(0,0,0,0)",
            showcountries=True,
            countrycolor="rgba(148, 163, 184, 0.35)",
        )
        fig_india.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="#f8fafc",
            margin={"r": 0, "t": 10, "l": 0, "b": 0},
            height=420,
        )
        st.plotly_chart(fig_india, use_container_width=True)
        st.dataframe(state_df[["State", "Risk Score"]].head(6), use_container_width=True, hide_index=True)

    else:
        st.subheader("📍 Tamil Nadu District & Hub Deep Dive")
        tn_rows = []
        for hub, base_score, detail in scenario["tn_alerts"]:
            lat, lon = TN_HUB_COORDS.get(hub, (11.1271, 78.6569))
            risk = round((base_score / 100.0) * severity, 1)
            tn_rows.append({"TN Hub": hub, "Risk Score": risk, "Impact Alert": detail, "lat": lat, "lon": lon})
        tn_df = pd.DataFrame(tn_rows)

        fig_tn = px.scatter_mapbox(
            tn_df,
            lat="lat",
            lon="lon",
            size="Risk Score",
            color="Risk Score",
            hover_name="TN Hub",
            hover_data={"Impact Alert": True, "lat": False, "lon": False},
            color_continuous_scale="YlOrRd",
            range_color=[0, 100],
            zoom=6.1,
            center={"lat": 10.9, "lon": 78.6},
            mapbox_style="carto-darkmatter",
        )
        fig_tn.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#f8fafc",
            margin={"r": 0, "t": 10, "l": 0, "b": 0},
            height=420,
        )
        st.plotly_chart(fig_tn, use_container_width=True)

        for _, row in tn_df.iterrows():
            st.markdown(
                f"""
                <div class="glass-alert">
                    <strong>{row['TN Hub']} (Risk: {row['Risk Score']}/100)</strong><br/>
                    <span style="font-size: 0.9rem; color: #e2e8f0;">{row['Impact Alert']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

with right_col:
    st.subheader("📈 Nifty Sector Impact: Downfall vs. Safe Havens")
    sector_rows = [
        {"Sector": sec, "Impact Score": round((val / 100.0) * severity, 1)}
        for sec, val in scenario["market_sectors"].items()
    ]
    sec_df = pd.DataFrame(sector_rows).sort_values("Impact Score")
    colors = ["#f87171" if v < 0 else "#34d399" for v in sec_df["Impact Score"]]

    fig_sec = go.Figure(
        go.Bar(
            x=sec_df["Impact Score"],
            y=sec_df["Sector"],
            orientation="h",
            marker_color=colors,
        )
    )
    fig_sec.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#f8fafc",
        xaxis_title="Projected Exposure (-100 Downfall Risk to +100 Safe Haven)",
        xaxis_range=[-100, 100],
        xaxis=dict(gridcolor="rgba(148, 163, 184, 0.15)"),
        yaxis=dict(gridcolor="rgba(148, 163, 184, 0.08)"),
        margin={"r": 10, "t": 10, "l": 10, "b": 10},
        height=320,
    )
    st.plotly_chart(fig_sec, use_container_width=True)

    st.subheader("Live / Latest NSE Watchlist")
    st.dataframe(market_df, use_container_width=True, hide_index=True)

    st.subheader("🛡️ Recommended Early Actions")
    for action in scenario["policy_actions"]:
        st.markdown(
            f"""
            <div class="glass-action">
                <span style="font-size: 0.92rem; color: #ecfdf5;">{action}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.caption(
    "Disclaimer: RippleEngine is an early-warning supply-chain & sector-sensitivity simulation for hackathon demonstration—not financial advice."
)