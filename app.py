# app.py — Ripple Engine: India & Tamil Nadu Supply Chain, Market & Career Resilience Radar
import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import folium
from streamlit_folium import st_folium
import random

from data import (
    PREVENTION_QUOTES,
    CARGO_CORRIDORS,
    DAILY_PRICE_HIKES,
    CRISIS_SCENARIOS,
    PERSONA_IMPACTS,
    CAREER_SCOPE_2026
)
from live_feeds import fetch_live_supply_news

# 1. Page Configuration
st.set_page_config(
    page_title="Ripple Engine | India & TN Resilience Radar",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Load Custom Sunset-Navy Glassmorphism CSS
def load_css(file_name):
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_css("style.css")

# 3. Sidebar Navigation
with st.sidebar:
    st.markdown("## 🌐 RIPPLE ENGINE")
    st.caption("India & Tamil Nadu Early-Warning Radar")
    st.markdown("---")

    page = st.radio(
        "Navigate Radar Modules",
        [
            "🚢 Live India & TN Cargo Map",
            "🚨 Global Crisis & Crash Simulator",
            "👥 Who Gets Hit? (Every Citizen)",
            "🎓 2026 Career & Scope Survival"
        ]
    )

    st.markdown("---")
    st.markdown("### 🛡️ Core Philosophy")
    st.info("“Prevented before it comes to your doorstep.”")

    st.markdown("### 📍 Monitored TN Hubs")
    st.markdown(
        "- **Chennai Port** (Containers & Chips)\n"
        "- **Kamarajar Ennore** (Crude & LNG)\n"
        "- **Thoothukudi Port** (Fertilizers & Coal)\n"
        "- **Chennai Airport** (Gold & Pharma APIs)\n"
        "- **Avadi / Sriperumbudur** (Rail & Auto)"
    )

# Rotating Quote Banner at Top of Every Page
quote_of_moment = random.choice(PREVENTION_QUOTES)
st.markdown(
    f"""
    <div class="quote-ribbon">
        <span>🛡️</span>
        <span>{quote_of_moment}</span>
    </div>
    """,
    unsafe_allow_html=True
)

# ==============================================================================
# PAGE 1: LIVE INDIA & TAMIL NADU CARGO TRACKING MAP + DAILY PRICE HIKES
# ==============================================================================
if page == "🚢 Live India & TN Cargo Map":
    st.markdown(
        """
        <div class="hero-banner">
            <h1>Live Supply Cargo Radar: India & Tamil Nadu</h1>
            <p>Tracking raw materials via Ship 🚢, Flight ✈️ & Train 🚆 — connecting global bottlenecks to today's everyday prices.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Top 3 Sunset Gradient Summary Cards
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            """
            <div class="sunset-card">
                <h3>🚢 Active Cargo Corridors</h3>
                <div class="big-num">5 Critical Lanes</div>
                <div>3 Sea Ports • 1 Air Hub • 1 Rail Corridor into TN</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with c2:
        st.markdown(
            """
            <div class="sunset-card">
                <h3>🪙 Chennai 24K Gold Pulse</h3>
                <div class="big-num">₹78,450 / 10g</div>
                <div>▲ +1.8% Safe-Haven Hedge on Chokepoint Tension</div>
            </div>
            """,
            unsafe_allow_html=True
        )
    with c3:
        st.markdown(
            """
            <div class="sunset-card">
                <h3>📈 NIFTY 50 Risk Meter</h3>
                <div class="big-num">24,180 (-0.9%)</div>
                <div>Auto, Electronics & Oil Marketing Stocks on Watch</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # Filter Cargo by Transport Mode
    col_map, col_details = st.columns([1.45, 1])

    with col_map:
        st.subheader("🗺️ Live Raw Material Cargo Map (India & Tamil Nadu)")
        mode_filter = st.multiselect(
            "Filter Transport Mode:",
            ["Ship", "Flight", "Train"],
            default=["Ship", "Flight", "Train"]
        )

        # Create Interactive Folium Map centered on Indian Ocean / Tamil Nadu
        m = folium.Map(location=[14.5, 76.0], zoom_start=4, tiles="CartoDB dark_matter")

        # Highlight Tamil Nadu Destination Hubs
        tn_hubs = [
            ("Chennai Port & Airport (TN)", [13.0827, 80.2707], "Semiconductors, Gold, Pharma APIs"),
            ("Kamarajar Ennore Port (TN)", [13.2356, 80.3269], "Crude Oil & LNG Energy Hub"),
            ("Thoothukudi Port (TN)", [8.7642, 78.1348], "Fertilizers, Potash & Industrial Raw Materials"),
            ("Avadi / Sriperumbudur Belt (TN)", [13.1143, 80.1018], "Rail Freight & Manufacturing Hub")
        ]
        for hub_name, coords, desc in tn_hubs:
            folium.CircleMarker(
                location=coords,
                radius=8,
                color="#ff7e5f",
                fill=True,
                fill_color="#ff7e5f",
                fill_opacity=0.9,
                popup=f"<b>{hub_name}</b><br>{desc}"
            ).add_to(m)

        # Plot Cargo Routes & Mode Emojis (🚢, ✈️, 🚆)
        filtered_cargos = [c for c in CARGO_CORRIDORS if c["mode"] in mode_filter]
        for cargo in filtered_cargos:
            line_color = "#ef4444" if cargo["risk"] == "High" else ("#f59e0b" if cargo["risk"] == "Warning" else "#10b981")
            folium.PolyLine(
                locations=cargo["route_coords"],
                color=line_color,
                weight=3.5,
                opacity=0.85,
                dash_array="8, 6" if cargo["mode"] == "Flight" else None,
                tooltip=f"{cargo['icon']} {cargo['cargo']} ({cargo['status']})"
            ).add_to(m)

            # Custom HTML Marker with Transport Emoji
            icon_html = f"""
            <div style="font-size: 22px; background: rgba(18,19,36,0.9); border: 2px solid {line_color};
                        border-radius: 50%; width: 36px; height: 36px; display: flex;
                        align-items: center; justify-content: center; box-shadow: 0 0 12px {line_color};">
                {cargo['icon']}
            </div>
            """
            folium.Marker(
                location=cargo["current_pos"],
                icon=folium.DivIcon(html=icon_html),
                popup=f"<b>{cargo['icon']} {cargo['cargo']}</b><br>Origin: {cargo['origin']}<br>To: {cargo['destination']}<br>Status: {cargo['status']}"
            ).add_to(m)

        st_folium(m, width=None, height=470)

    with col_details:
        st.subheader("📦 Active Shipment Telemetry")
        for cargo in filtered_cargos:
            badge_cls = "badge-high" if cargo["risk"] == "High" else ("badge-warn" if cargo["risk"] == "Warning" else "badge-safe")
            st.markdown(
                f"""
                <div class="glass-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span style="font-size:1.15rem; font-weight:700;">{cargo['icon']} {cargo['cargo']}</span>
                        <span class="{badge_cls}">{cargo['status']}</span>
                    </div>
                    <p style="margin:6px 0; font-size:0.9rem; color:#cbd5e1;">
                        <b>Route:</b> {cargo['origin']} ➔ <b>{cargo['destination']}</b><br>
                        <b>Chokepoint:</b> {cargo['chokepoint']}
                    </p>
                    <p style="margin:0; font-size:0.88rem; color:#ffb47b;">
                        <b>Local Effect:</b> {cargo['daily_impact']}
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

    # Visual Gallery of Monitored Raw Material Corridors
    st.markdown("---")
    st.subheader("📸 Visual Corridor & Raw Material Watch")
    img_cols = st.columns(3)
    for idx, cargo in enumerate(CARGO_CORRIDORS[:3]):
        with img_cols[idx]:
            st.image(cargo["image"], use_container_width=True)
            st.markdown(f"**{cargo['icon']} {cargo['cargo']}**")
            st.caption(f"Destination: {cargo['destination']} | Status: {cargo['status']}")

    # Connecting the Dots: Everyday Price Hikes ("Because of...")
    st.markdown("---")
    st.subheader("🔗 Connecting the Dots: Today's Price Hikes in Day-to-Day Products")
    hike_cols = st.columns(2)
    for idx, item in enumerate(DAILY_PRICE_HIKES):
        with hike_cols[idx % 2]:
            st.markdown(
                f"""
                <div class="glass-card">
                    <span class="badge-warn">{item['category']}</span>
                    <h4 style="margin:10px 0 6px 0; color:#ffffff;">{item['product']}</h4>
                    <p style="font-size:0.92rem; color:#e2e8f0;"><b>Because of:</b> {item['because_of']}</p>
                    <div class="dot-connector">
                        <b>⚡ Dot-to-Dot Chain:</b><br>
                        <span style="color:#feb47b;">{item['dot_chain']}</span>
                    </div>
                    <p style="margin:0; font-size:0.88rem; color:#6ee7b7;"><b>🛡️ Smart Action:</b> {item['action_tip']}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    # Live News Feed Strip
    st.markdown("---")
    news_items, last_updated = fetch_live_supply_news()
    st.subheader(f"📡 Live Global Supply & Market Wire (Updated: {last_updated})")
    for news in news_items:
        st.markdown(f"- **[{news['tag']}]** {news['title']} — *{news['source']}*")


# ==============================================================================
# PAGE 2: GLOBAL CRISIS & STOCK / GOLD CRASH SIMULATOR (JUDGE DEMO PAGE)
# ==============================================================================
elif page == "🚨 Global Crisis & Crash Simulator":
    st.markdown(
        """
        <div class="hero-banner">
            <h1>Global Crisis & Market Crash Simulator</h1>
            <p>Interactive Judge Demonstration: Trigger a geopolitical shock to see cascading supply failures, Gold surges, and Stock Market crashes.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    selected_crisis = st.selectbox(
        "⚡ Select a Global Crisis Scenario to Simulate:",
        list(CRISIS_SCENARIOS.keys())
    )

    severity = st.slider("Shock Intensity Multiplier (1x = Regional Tension, 3x = Full Embargo/War)", 1.0, 3.0, 1.5, 0.5)
    scenario = CRISIS_SCENARIOS[selected_crisis]

    # Alert Header
    st.markdown(
        f"""
        <div class="glass-card pulse-alert" style="border-left: 6px solid #ef4444;">
            <h3 style="color:#fca5a5; margin-top:0;">{scenario['headline']}</h3>
            <p style="font-size:1rem; line-height:1.6;">{scenario['origin_story']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # Cascading Chain Visual + Market Crash Chart
    col_chain, col_chart = st.columns([1, 1.3])

    with col_chain:
        st.subheader(" dominoes: How the Shock Reaches You")
        for step in scenario["chain_steps"]:
            st.markdown(
                f"""
                <div class="dot-connector" style="margin:8px 0;">
                    <span style="font-weight:700; color:#ffb47b;">{step}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown(
            f"""
            <div class="glass-card" style="border-color:#10b981;">
                <h4 style="color:#6ee7b7; margin-top:0;">🛡️ Prevention Before It Hits Your Doorstep</h4>
                <p style="margin-bottom:0;">{scenario['prevention_plan']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_chart:
        st.subheader("📉 Simulated NIFTY 50 Crash vs. 🪙 Gold Safe-Haven Surge")
        days = [f"Day {i}" for i in range(1, 31)]
        np.random.seed(42)

        # Simulate NIFTY crash and Gold spike scaled by severity
        nifty_base = 24200
        gold_base = 78400
        nifty_series = [nifty_base]
        gold_series = [gold_base]

        for d in range(1, 30):
            drop_factor = -0.0045 * severity + np.random.normal(0, 0.003)
            gold_factor = 0.0052 * severity + np.random.normal(0, 0.0025)
            nifty_series.append(round(nifty_series[-1] * (1 + drop_factor), 2))
            gold_series.append(round(gold_series[-1] * (1 + gold_factor), 2))

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=days, y=nifty_series, name="NIFTY 50 Index (Crash)",
            line=dict(color="#ef4444", width=3.5), yaxis="y1"
        ))
        fig.add_trace(go.Scatter(
            x=days, y=gold_series, name="24K Gold ₹/10g (Surge)",
            line=dict(color="#fbbf24", width=3.5, dash="dot"), yaxis="y2"
        ))

        fig.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(22,24,44,0.6)",
            font=dict(color="#f8fafc"),
            height=360,
            margin=dict(l=20, r=20, t=30, b=20),
            yaxis=dict(title="NIFTY 50 Points", showgrid=False),
            yaxis2=dict(title="Gold Rate (₹/10g)", overlaying="y", side="right", showgrid=False),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig, use_container_width=True)

        m1, m2 = st.columns(2)
        with m1:
            st.error(f"**Stock Market Impact:** {scenario['nifty_change']} (at {severity}x intensity)")
        with m2:
            st.warning(f"**Gold Rate Impact:** {scenario['gold_change']} (at {severity}x intensity)")

    # What Is At Risk Box
    st.subheader("⚠️ Who & What Is Immediately At Risk?")
    risk_cols = st.columns(len(scenario["at_risk"]))
    for idx, risk_item in enumerate(scenario["at_risk"]):
        with risk_cols[idx]:
            st.markdown(
                f"""
                <div class="glass-card" style="text-align:center; border-top: 3px solid #ef4444;">
                    <div style="font-size:1.5rem;">🚨</div>
                    <p style="font-size:0.9rem; font-weight:600; margin-top:8px;">{risk_item}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# ==============================================================================
# PAGE 3: WHO GETS HIT? (EVERY CITIZEN & BUSINESS IMPACT ANALYZER)
# ==============================================================================
elif page == "👥 Who Gets Hit? (Every Citizen)":
    st.markdown(
        """
        <div class="hero-banner">
            <h1>Personal & Business Impact Radar</h1>
            <p>Select your role in society to see how global raw material bans, fuel conflicts, and supply shocks affect your livelihood.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    selected_role = st.selectbox(
        "👤 Choose Your Category / Profession:",
        list(PERSONA_IMPACTS.keys())
    )

    role_data = PERSONA_IMPACTS[selected_role]

    col_left, col_right = st.columns([1.2, 1])

    with col_left:
        st.markdown(
            f"""
            <div class="glass-card">
                <h2>{role_data['emoji']} {selected_role}</h2>
                <span class="badge-high">Primary Threat: {role_data['primary_threat']}</span>
                <h4 style="margin-top:16px; color:#ffb47b;">🔍 How a Global Shock Hits You Directly:</h4>
                <p style="font-size:1.02rem; line-height:1.65;">{role_data['how_it_hits']}</p>
                <div class="dot-connector">
                    <b>📡 Early Warning Signal to Watch:</b><br>
                    <span style="color:#fcd34d;">{role_data['early_warning_signal']}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col_right:
        st.markdown(
            f"""
            <div class="sunset-card">
                <h3>🛡️ Actionable Survival Checklist</h3>
                <p style="opacity:0.9;">Do this before the price hike or shortage reaches your doorstep:</p>
            </div>
            """,
            unsafe_allow_html=True
        )
        st.markdown("<br>", unsafe_allow_html=True)
        for idx, step in enumerate(role_data["survival_action"], 1):
            st.markdown(
                f"""
                <div class="glass-card" style="border-left: 4px solid #10b981;">
                    <b>Step {idx}:</b> {step}
                </div>
                """,
                unsafe_allow_html=True
            )

    # Quick Overview Grid of All Categories
    st.markdown("---")
    st.subheader("🌍 All-Society Quick Risk Matrix")
    grid_cols = st.columns(3)
    for idx, (r_name, r_info) in enumerate(PERSONA_IMPACTS.items()):
        with grid_cols[idx % 3]:
            st.markdown(
                f"""
                <div class="glass-card">
                    <h4>{r_info['emoji']} {r_name}</h4>
                    <p style="font-size:0.86rem; color:#fca5a5;"><b>Threat:</b> {r_info['primary_threat']}</p>
                    <p style="font-size:0.84rem; color:#cbd5e1;">{r_info['survival_action'][0]}</p>
                </div>
                """,
                unsafe_allow_html=True
            )


# ==============================================================================
# PAGE 4: 2026 CAREER & SCOPE SURVIVAL GUIDE (GET BACK ON YOUR FEET)
# ==============================================================================
elif page == "🎓 2026 Career & Scope Survival":
    st.markdown(
        """
        <div class="hero-banner">
            <h1>2026 Career & Scope Survival Guide</h1>
            <p>Which fields are losing scope in 2026 due to AI & global shifts — and the exact roadmap to pivot and get back on your feet.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.info(
        "💡 **Why This Matters:** Just like raw materials face export bans, traditional jobs face AI automation shocks. "
        "If your current degree or 9-to-5 role is losing scope in 2026, use the verified pivot paths below."
    )

    for item in CAREER_SCOPE_2026:
        with st.expander(f"⚠️ {item['field']}  —  [{item['scope_status']}]", expanded=True):
            c_risk, c_fix = st.columns([1, 1.2])

            with c_risk:
                st.markdown(
                    f"""
                    <div class="glass-card" style="border-left: 4px solid #ef4444;">
                        <h4 style="color:#fca5a5; margin-top:0;">❌ Why Scope Is Shrinking in 2026</h4>
                        <p>{item['why_at_risk']}</p>
                        <h5 style="color:#6ee7b7; margin-bottom:6px;">✅ High-Scope Pivot Roles:</h5>
                        <ul>
                            {''.join([f'<li><b>{role}</b></li>' for role in item['pivot_roles']])}
                        </ul>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with c_fix:
                st.markdown(
                    f"""
                    <div class="glass-card" style="border-left: 4px solid #10b981;">
                        <h4 style="color:#6ee7b7; margin-top:0;">🚀 How to Get Back on Your Feet (Action Plan)</h4>
                        <ul>
                            {''.join([f'<li style="margin-bottom:8px;">{step}</li>' for step in item['step_by_step_fix']])}
                        </ul>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
