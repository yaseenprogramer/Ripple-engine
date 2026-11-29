"""
RippleEngine — Static domain data: crisis scenarios, coordinates, and NSE watchlist.
"""

CRISIS_SCENARIOS = {
    "Strait of Hormuz / Middle East Oil & LPG Blockade": {
        "summary": (
            "Disrupts crude oil and LPG tankers heading to Indian west/east coast ports. "
            "Triggers fuel inflation, commercial LPG deficits, and hotel/transport price hikes."
        ),
        "primary_commodities": ["Crude Oil", "LPG / Cooking Gas", "Naphtha & Petrochemicals"],
        "india_weights": {
            "Tamil Nadu": 0.88,
            "Maharashtra": 0.92,
            "Gujarat": 0.95,
            "Kerala": 0.85,
            "Karnataka": 0.82,
            "Delhi": 0.86,
            "Uttar Pradesh": 0.78,
            "West Bengal": 0.76,
            "Punjab": 0.79,
            "Telangana": 0.80,
            "Rajasthan": 0.74,
            "Odisha": 0.70,
        },
        "tn_alerts": [
            ("Chennai & Ennore Ports", 90, "Imported LPG & crude tanker delays; coastal fuel buffer stress."),
            ("Hotels & Households (Chennai/Madurai/Coimbatore)", 92, "Commercial LPG cylinder deficit risk -> switch to firewood/electric -> hotel food price hike."),
            ("Sriperumbudur & Hosur Industry", 72, "Higher diesel logistics & petrochemical packaging costs."),
            ("Cauvery Delta Agriculture", 65, "Diesel pump-set & tractor operating cost spike."),
        ],
        "market_sectors": {
            "Aviation (IndiGo)": -85,
            "Paints & Chemicals (Asian Paints)": -75,
            "Tyres & Auto (MRF / Maruti)": -60,
            "Oil Marketing (BPCL / IOC)": -55,
            "Upstream Oil (ONGC)": 75,
            "Gold ETFs (GOLDBEES)": 80,
            "Defense PSUs (HAL / BEL)": 65,
        },
        "policy_actions": [
            "Release strategic petroleum reserves and prioritize domestic/commercial LPG rationing.",
            "Alert Tamil Nadu hotel & MSME associations 3 weeks early to lock fuel/electric alternatives.",
        ],
    },
    "Red Sea Maritime Shipping Crisis": {
        "summary": (
            "Reroutes Asia-Europe container ships around Africa, spiking container freight "
            "rates by 2x-3x and delaying exports/imports at major Indian ports."
        ),
        "primary_commodities": ["Container Freight", "Textiles & Apparel", "Auto Components", "Edible Oils"],
        "india_weights": {
            "Tamil Nadu": 0.90,
            "Maharashtra": 0.94,
            "Gujarat": 0.91,
            "Karnataka": 0.76,
            "Telangana": 0.72,
            "Kerala": 0.78,
            "Uttar Pradesh": 0.68,
            "West Bengal": 0.75,
            "Delhi": 0.70,
            "Punjab": 0.66,
            "Rajasthan": 0.64,
            "Odisha": 0.69,
        },
        "tn_alerts": [
            ("Thoothukudi & Chennai Ports", 93, "Container dwell time rises; Europe-bound textile & leather shipments delayed."),
            ("Tiruppur & Coimbatore Textiles", 88, "Working-capital squeeze from delayed European buyer payments & higher freight."),
            ("Sriperumbudur Auto & Electronics", 80, "Imported European/Asian sub-assembly delays."),
            ("Wholesale Markets (Edible Oil)", 74, "Imported sunflower/palm oil landed cost rises."),
        ],
        "market_sectors": {
            "Textile Exporters": -80,
            "Auto Ancillaries": -65,
            "Specialty Chemicals": -55,
            "FMCG (Margin Pressure)": -40,
            "Shipping & Logistics (SCI)": 78,
            "Domestic Utilities (Power Grid)": 35,
            "IT Services (TCS / Infy)": 25,
        },
        "policy_actions": [
            "Provide temporary export-credit relief for Tiruppur & MSME textile exporters.",
            "Pre-stock imported edible oil buffers before retail kitchen prices spike.",
        ],
    },
    "Weak Monsoon / El Nino Drought": {
        "summary": (
            "Below-normal rainfall lowers reservoir storage, cuts rural farm income, "
            "and triggers food inflation across rice, pulses, and vegetables."
        ),
        "primary_commodities": ["Paddy / Rice", "Pulses & Vegetables", "Hydropower", "Rural Demand"],
        "india_weights": {
            "Tamil Nadu": 0.86,
            "Maharashtra": 0.88,
            "Karnataka": 0.87,
            "Uttar Pradesh": 0.85,
            "Punjab": 0.82,
            "Telangana": 0.80,
            "Rajasthan": 0.84,
            "Odisha": 0.77,
            "West Bengal": 0.75,
            "Gujarat": 0.76,
            "Kerala": 0.72,
            "Delhi": 0.68,
        },
        "tn_alerts": [
            ("Cauvery Delta (Thanjavur / Tiruvarur)", 94, "Mettur reservoir stress; Kuruvai/Samba paddy yield risk."),
            ("Hotels & Households (TN Retail)", 85, "Rice, dal, and vegetable (tomato/onion) inflation hits daily meals."),
            ("TN Power Grid (Summer Peak)", 79, "Lower hydro generation + higher agricultural/AC cooling demand."),
            ("Coimbatore Agri-Pumps", 58, "Mixed impact: pump demand rises, but farm cash flow tightens."),
        ],
        "market_sectors": {
            "Rural FMCG (HUL / Dabur)": -70,
            "Two-Wheelers & Tractors (Hero / M&M)": -65,
            "Fertilizers (Coromandel)": -50,
            "Sugar & Agri-Retail": -45,
            "IT Services (TCS / Infy)": 45,
            "Export Pharma (Sun Pharma)": 40,
            "Gold ETFs (GOLDBEES)": 35,
        },
        "policy_actions": [
            "Trigger early buffer-stock grain & pulse releases through fair-price shops.",
            "Advise delta farmers on short-duration drought-tolerant crop varieties.",
        ],
    },
    "Semiconductor & Pharma API Export Restriction": {
        "summary": (
            "Export controls in East Asia restrict chips and Active Pharmaceutical Ingredients (APIs), "
            "stalling factory assembly lines and raising medicine input costs."
        ),
        "primary_commodities": ["Automotive Chips", "Electronics Modules", "Pharma APIs"],
        "india_weights": {
            "Tamil Nadu": 0.91,
            "Maharashtra": 0.86,
            "Karnataka": 0.89,
            "Telangana": 0.90,
            "Gujarat": 0.87,
            "Delhi": 0.75,
            "Uttar Pradesh": 0.74,
            "West Bengal": 0.62,
            "Punjab": 0.60,
            "Kerala": 0.61,
            "Rajasthan": 0.58,
            "Odisha": 0.55,
        },
        "tn_alerts": [
            ("Sriperumbudur & Oragadam Auto/EV Belt", 94, "ECU/chip shortages slow passenger car & EV two-wheeler assembly."),
            ("Hosur Electronics & EV Hub", 90, "Battery-management & controller module bottlenecks."),
            ("Chennai & Ennore Ports", 76, "Inbound electronics container volume drops."),
            ("Hospitals & Pharmacies (TN)", 68, "Price pressure on key antibiotic & chronic-care formulations."),
        ],
        "market_sectors": {
            "Automobiles & EVs (Tata Motors / M&M)": -82,
            "Consumer Electronics (Dixon)": -70,
            "Formulation Pharma (Dependent on APIs)": -55,
            "Domestic API Makers (Divis / Laurus)": 65,
            "IT & Engineering R&D": 30,
            "Gold ETFs (GOLDBEES)": 40,
        },
        "policy_actions": [
            "Audit critical hospital API inventories for 60-day buffer coverage.",
            "Fast-track alternative supplier clearances for Tamil Nadu auto & EV plants.",
        ],
    },
}

INDIA_STATE_COORDS = {
    "Tamil Nadu": (11.1271, 78.6569),
    "Maharashtra": (19.7515, 75.7139),
    "Gujarat": (22.2587, 71.1924),
    "Karnataka": (15.3173, 75.7139),
    "Kerala": (10.8505, 76.2711),
    "Telangana": (18.1124, 79.0193),
    "Delhi": (28.7041, 77.1025),
    "Uttar Pradesh": (26.8467, 80.9462),
    "Punjab": (31.1471, 75.3412),
    "West Bengal": (22.9868, 87.8550),
    "Rajasthan": (27.0238, 74.2179),
    "Odisha": (20.9517, 85.0985),
}

TN_HUB_COORDS = {
    "Chennai & Ennore Ports": (13.0827, 80.2707),
    "Thoothukudi & Chennai Ports": (8.7642, 78.1348),
    "Sriperumbudur & Hosur Industry": (12.9675, 79.9419),
    "Sriperumbudur & Oragadam Auto/EV Belt": (12.9675, 79.9419),
    "Sriperumbudur Auto & Electronics": (12.9675, 79.9419),
    "Hosur Electronics & EV Hub": (12.7409, 77.8253),
    "Tiruppur & Coimbatore Textiles": (11.1085, 77.3411),
    "Coimbatore Agri-Pumps": (11.0168, 76.9558),
    "Cauvery Delta (Thanjavur / Tiruvarur)": (10.7870, 79.1378),
    "Cauvery Delta Agriculture": (10.7870, 79.1378),
    "Hotels & Households (Chennai/Madurai/Coimbatore)": (9.9252, 78.1198),
    "Hotels & Households (TN Retail)": (9.9252, 78.1198),
    "Wholesale Markets (Edible Oil)": (11.6643, 78.1460),
    "TN Power Grid (Summer Peak)": (11.3410, 77.7172),
    "Hospitals & Pharmacies (TN)": (13.0475, 80.2090),
}

TICKER_WATCHLIST = {
    "Nifty 50": "^NSEI",
    "IndiGo (Aviation)": "INDIGO.NS",
    "Asian Paints": "ASIANPAINT.NS",
    "ONGC (Oil)": "ONGC.NS",
    "Gold ETF": "GOLDBEES.NS",
    "TCS (IT)": "TCS.NS",
    "HAL (Defense)": "HAL.NS",
}