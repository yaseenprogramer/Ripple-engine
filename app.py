"""
RippleEngine — Clear, Self-Explanatory Glassmorphism Dashboard
Fixes Plotly 6.x map compatibility (scatter_map) and puts all controls up front.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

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

# Load customizable CSS
css_path = Path(__file__).parent / "style.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

# 1. Simple Hero Header
st.markdown(
    """
    <div class="hero-box">
        <h1 class="hero-title">🌊 RippleEngine</h1>
        <p class="hero-sub">
            Pick a global crisis below to see how it ripples into <strong>India's states</strong>,
            <strong>Tamil Nadu's daily essentials (LPG, food, factories)</strong>, and <strong>Nifty stock sectors</strong>.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Fetch live telemetry (with safe offline fallback)
weather = fetch_tn_weather()
gdelt = fetch_gdelt_tension()
crude = fetch_brent_crude_trend()
market_df, market_source = fetch_market_snapshot()
early_warnings = detect_early_warnings(weather, gdelt, crude)

# 2. Live Early-Warning Radar (3 clean glass pills)
r_cols = st.columns(3)
for idx, item in enumerate(early_warnings):
    with r_cols[idx]:
        st.markdown(
            f"""
            <div class="radar-pill">
                <div class="pill-tag {item['badge_class']}">
                    <span class="live-dot"></span> {item['level']} RISK
                </div>
                <div style="font-weight: 700; font-size: 0.98rem; margin-bottom: 0.25rem;">
                    {item['title']}
                </div>
                <div style="font-size: 0.85rem; color: #cbd5e1; line-height: 1.4;">
                    {item['detail']}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.write("")

# 3. Main Controls Right on the Page (No hidden sidebar needed!)
c1, c2, c3 = st.columns([1.8, 1.0, 1.2])
with c1:
    selected_crisis = st.selectbox(
        "1. Choose a Global / Climate Crisis to Simulate",
        list(CRISIS_SCENARIOS.keys()),
    )
with c2:
    severity = st.slider("2. Crisis Severity (%)", min_value=20, max_value=100, value=75, step=5)
with c3:
    zoom_view = st.radio(
        "3. Map Zoom",
        ["All India (States)", "Tamil Nadu (Deep Dive)"],
        horizontal=True,
    )

scenario = CRISIS_SCENARIOS[selected_crisis]

# 4. Visual Domino Chain: Global Trigger -> Local Impact -> Stock Market
top_losers = [s for s, v in sorted(scenario["market_sectors"].items(), key=lambda x: x[1])[:2]]
top_winners = [s for s, v in sorted(scenario["market_sectors"].items(), key=lambda x: x[1], reverse=True)[:2]]

d1, d2, d3 = st.columns(3)
with d1:
    st.markdown(
        f"""
        <div class="domino-card">
            <div class="domino-step">Step 1 &bull; Global Trigger</div>
            <div style="font-weight: 700; margin-bottom: 0.3rem;">{selected_crisis}</div>
            <div style="font-size: 0.86rem; color: #cbd5e1;">{scenario['summary']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with d2:
    st.markdown(
        f"""
        <div class="domino-card">
            <div class="domino-step">Step 2 &bull; What Gets Scarce</div>
            <div style="font-weight: 700; margin-bottom: 0.3rem;">{", ".join(scenario['primary_commodities'])}</div>
            <div style="font-size: 0.86rem; color: #cbd5e1;">{scenario['tn_alerts'][0][2]}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with d3:
    st.markdown(
        f"""
        <div class="domino-card">
            <div class="domino-step">Step 3 &bull; Nifty Market Ripple</div>
            <div style="font-size: 0.88rem; color: #fca5a5;"><strong>At Risk:</strong> {", ".join(top_losers)}</div>
            <div style="font-size: 0.88rem; color: #6ee7b7; margin-top: 0.35rem;"><strong>Safe Havens:</strong> {", ".join(top_winners)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")

# 5. Two-Column Deep Dive: Map on Left | Stock Impact & Actions on Right
left_col, right_col = st.columns([1.2, 1.0])

with left_col:
    if zoom_view.startswith("All India"):
        st.subheader("🇮🇳 India State-by-State Risk Map")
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
            projection_scale=4.3,
            showland=True,
            landcolor="rgba(30, 41, 59, 0.9)",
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

        st.markdown("**Top 5 Most Exposed States**")
        st.dataframe(state_df[["State", "Risk Score"]].head(5), use_container_width=True, hide_index=True)

    else:
        st.subheader("📍 Tamil Nadu District & Hub Risk Map")
        tn_rows = []
        for hub, base_score, detail in scenario["tn_alerts"]:
            lat, lon = TN_HUB_COORDS.get(hub, (11.1271, 78.6569))
            risk = round((base_score / 100.0) * severity, 1)
            tn_rows.append({"TN Hub": hub, "Risk Score": risk, "Impact Alert": detail, "lat": lat, "lon": lon})
        tn_df = pd.DataFrame(tn_rows)

        # Plotly 6.x uses scatter_map; Plotly 5.x uses scatter_mapbox
        if hasattr(px, "scatter_map"):
            fig_tn = px.scatter_map(
                tn_df,
                lat="lat",
                lon="lon",
                size="Risk Score",
                color="Risk Score",
                hover_name="TN Hub",
                hover_data={"Impact Alert": True, "lat": False, "lon": False},
                color_continuous_scale="YlOrRd",
                range_color=[0, 100],
                zoom=6.0,
                center={"lat": 10.9, "lon": 78.6},
                map_style="carto-darkmatter",
            )
        else:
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
                zoom=6.0,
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
                    <span style="font-size: 0.88rem; color: #e2e8f0;">{row['Impact Alert']}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

with right_col:
    st.subheader("📈 Nifty Sector Downfall vs. Safe Havens")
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
        xaxis_title="Negative = Downfall Risk | Positive = Safe Haven",
        xaxis_range=[-100, 100],
        xaxis=dict(gridcolor="rgba(148, 163, 184, 0.15)"),
        yaxis=dict(gridcolor="rgba(148, 163, 184, 0.08)"),
        margin={"r": 10, "t": 10, "l": 10, "b": 10},
        height=310,
    )
    st.plotly_chart(fig_sec, use_container_width=True)

    st.subheader("🛡️ Recommended Early Actions")
    for action in scenario["policy_actions"]:
        st.markdown(
            f"""
            <div class="glass-action">
                <span style="font-size: 0.9rem; color: #ecfdf5;">{action}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with st.expander(f"Live / Latest NSE Watchlist ({market_source})"):
        st.dataframe(market_df, use_container_width=True, hide_index=True)

st.caption(
    f"Sources: {weather['source']} | {gdelt['source']} | {crude['source']} — Early-warning simulation for demonstration, not financial advice."
)
