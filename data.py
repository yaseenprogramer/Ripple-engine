# data.py — Structured Resilience & Supply Chain Intelligence for India & Tamil Nadu

PREVENTION_QUOTES = [
    "“Prevention is better than cure — spot the global ripple before it knocks on your doorstep.”",
    "“A bottleneck 5,000 kilometers away today is a price tag at your local Tamil Nadu market next month.”",
    "“Smart families, shop owners, and students don't panic during a crisis — they prepare before the wave arrives.”",
    "“Connecting the dots between global cargo lanes and your daily wallet is the ultimate financial shield.”"
]

# Live Cargo Corridors heading into India & Tamil Nadu
CARGO_CORRIDORS = [
    {
        "id": "TN-SHIP-01",
        "mode": "Ship",
        "icon": "🚢",
        "cargo": "Semiconductor Wafers & Neon-Etched Chips",
        "origin": "Hsinchu / Kaohsiung (Taiwan)",
        "destination": "Chennai Port, Tamil Nadu",
        "route_coords": [[22.6163, 120.3133], [14.5995, 114.0], [1.2644, 103.8222], [6.9271, 79.8612], [13.0827, 80.2707]],
        "current_pos": [6.9271, 79.8612],
        "status": "Delayed (+6 Days)",
        "risk": "High",
        "chokepoint": "Strait of Malacca Congestion",
        "image": "https://images.unsplash.com/photo-1586528116311-ad8dd3c8310d?auto=format&fit=crop&w=800&q=80",
        "daily_impact": "Mid-range smartphones, smart TVs, and Chennai auto-ECU units face a 6–9% price hike."
    },
    {
        "id": "TN-SHIP-02",
        "mode": "Ship",
        "icon": "🚢",
        "cargo": "Crude Petroleum & Liquefied Natural Gas",
        "origin": "Ras Tanura (Saudi Arabia) / Persian Gulf",
        "destination": "Kamarajar (Ennore) Port, Tamil Nadu",
        "route_coords": [[26.6431, 50.1592], [26.5667, 56.2500], [18.5, 64.0], [8.5, 76.5], [13.2356, 80.3269]],
        "current_pos": [18.5, 64.0],
        "status": "Rerouting / High Alert",
        "risk": "High",
        "chokepoint": "Strait of Hormuz Naval Tension",
        "image": "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?auto=format&fit=crop&w=800&q=80",
        "daily_impact": "Diesel freight rates rise -> vegetables, milk, and private petrol bunk margins tighten across TN."
    },
    {
        "id": "TN-SHIP-03",
        "mode": "Ship",
        "icon": "🚢",
        "cargo": "Potash, Urea & Phosphate Fertilizers",
        "origin": "Aqaba (Jordan) / Red Sea Corridor",
        "destination": "V.O. Chidambaranar Port (Thoothukudi), TN",
        "route_coords": [[29.5321, 35.0063], [12.5833, 43.3333], [11.8, 58.0], [8.7642, 78.1348]],
        "current_pos": [12.5833, 43.3333],
        "status": "Diverted via Cape",
        "risk": "Warning",
        "chokepoint": "Bab-el-Mandeb / Red Sea Chokepoint",
        "image": "https://images.unsplash.com/photo-1592982537447-7440770cbfc9?auto=format&fit=crop&w=800&q=80",
        "daily_impact": "Cauvery delta & Madurai farmers face delayed fertilizer stock and higher cultivation input costs."
    },
    {
        "id": "IN-AIR-04",
        "mode": "Flight",
        "icon": "✈️",
        "cargo": "Active Pharmaceutical Ingredients (APIs) & Gold Bullion",
        "origin": "Zurich (Switzerland) / Frankfurt",
        "destination": "Chennai International Airport (MAA)",
        "route_coords": [[47.4582, 8.5555], [35.0, 32.0], [25.2532, 55.3657], [13.0067, 80.2206]],
        "current_pos": [25.2532, 55.3657],
        "status": "Airspace Detour (+4 Hrs)",
        "risk": "Warning",
        "chokepoint": "Middle East Airspace Corridor",
        "image": "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?auto=format&fit=crop&w=800&q=80",
        "daily_impact": "Life-saving medicine strip costs nudge up 4%; 24K Gold rate spikes on safe-haven buying."
    },
    {
        "id": "TN-RAIL-05",
        "mode": "Train",
        "icon": "🚆",
        "cargo": "Thermal Coal, Steel Coils & Lithium Battery Cells",
        "origin": "Visakhapatnam & Paradip Ports",
        "destination": "Avadi / Sriperumbudur Industrial Belt, TN",
        "route_coords": [[17.6868, 83.2185], [16.5062, 80.6480], [14.4426, 79.9865], [13.1143, 80.1018]],
        "current_pos": [14.4426, 79.9865],
        "status": "On Schedule (92% Load)",
        "risk": "Normal",
        "chokepoint": "East Coast Rail Freight Corridor",
        "image": "https://images.unsplash.com/photo-1474487548417-781cb71495f3?auto=format&fit=crop&w=800&q=80",
        "daily_impact": "Keeps Tamil Nadu EV assembly lines and TNEB thermal power plants running smoothly."
    }
]

# Everyday Product Price Hikes ("Because of...")
DAILY_PRICE_HIKES = [
    {
        "product": "Sunflower & Palm Cooking Oil (+₹18/Litre)",
        "category": "Kitchen & Housewives",
        "because_of": "Black Sea shipping insurance spikes & Indonesia palm export duty adjustments.",
        "dot_chain": "Black Sea Freight Delay ➔ Edible Oil Tanker Queue at Chennai Port ➔ Local Kirana Price +11%",
        "action_tip": "Buy a 15-day household buffer stock now before festival wholesale restocking."
    },
    {
        "product": "Budget & Mid-Range Smartphones (+₹1,500–₹2,800)",
        "category": "Students & Mobile Retail Shops",
        "because_of": "Ultra-pure Neon gas & specialty photoresist bottlenecks in semiconductor lithography.",
        "dot_chain": "Neon Purification Shortage ➔ 4nm/7nm Chip Allocation Cut ➔ Ritchie Street / Local Mobile Stock Shortage",
        "action_tip": "Mobile shop owners should lock distributor inventory; buyers should purchase before next batch billing."
    },
    {
        "product": "Tomatoes, Onions & Vegetables (+22% in TN Markets)",
        "category": "Common Man & Farmers",
        "because_of": "Diesel freight surcharge from Gulf crude tension + unseasonal highway rain delays.",
        "dot_chain": "Crude Oil +6% ➔ Lorry Diesel Cost Up ➔ Koyambedu Wholesale Transport Margin Added",
        "action_tip": "Switch to seasonal local produce; farmers should use cold-storage co-ops instead of distress selling."
    },
    {
        "product": "24K Gold Jewellery (+₹3,200 per 10g)",
        "category": "Families & Investors",
        "because_of": "Geopolitical conflict triggers global central banks and investors to dump stocks for gold.",
        "dot_chain": "Global War/Sanction Fear ➔ USD & Equity Volatility ➔ Safe-Haven Gold Rush in Chennai Bullion Market",
        "action_tip": "Avoid lump-sum jewellery buying on peak panic days; use staggered Sovereign Gold / SIP tranches."
    }
]

# Judge Simulation Scenarios (Page 2)
CRISIS_SCENARIOS = {
    "The Neon Gas & Chip Lithography Shock (2022–2026 Replay)": {
        "headline": "CRISIS ALERT: 50% of Global Semiconductor-Grade Neon Gas Purification Halted",
        "origin_story": (
            "Over 50% of the world’s semiconductor-grade neon gas—essential for excimer lasers that etch microchips—was purified "
            "in Mariupol and Odesa using byproduct gas from steel mills. When conflict halts purification, chip fabs in Taiwan "
            "and South Korea face severe wafer bottlenecks within 4 weeks."
        ),
        "chain_steps": [
            "1. Steel Mill Byproduct Halted (Eastern Europe)",
            "2. Neon Gas Supply Drops 50% (Laser Lithography Bottleneck)",
            "3. Chipmakers Cut Low-Margin Smartphone & Auto ECUs",
            "4. Chennai & Sriperumbudur Factories Slow Assembly",
            "5. Local Mobile Shops & Car Buyers Face +18% Price Hike & 45-Day Wait"
        ],
        "gold_change": "+14.5% (Surges to ₹89,400 / 10g)",
        "nifty_change": "-11.8% (Tech & Auto Stocks Crash)",
        "at_risk": [
            "Local Mobile Retail Shops (Zero stock of ₹12k–₹25k phones)",
            "Sriperumbudur & Oragadam Auto Component Workers",
            "Students & Freelancers needing laptops/GPUs",
            "IT Hardware Startups"
        ],
        "prevention_plan": "Diversify wafer sourcing to domestic fabs; local mobile retailers should pre-book fast-moving spare parts & refurbished inventory."
    },
    "Strait of Hormuz Crude Oil & Petrol Embargo": {
        "headline": "CRISIS ALERT: Maritime Blockade Halts 20% of Global Petroleum Tankers",
        "origin_story": (
            "Naval conflict blocks tanker traffic through the Strait of Hormuz. India imports over 80% of its crude oil needs, "
            "meaning refineries in Manali (Chennai) face immediate feedstock rationing and freight insurance skyrockets."
        ),
        "chain_steps": [
            "1. Strait of Hormuz Tanker Insurance Cancelled",
            "2. Brent Crude Jumps from $78 to $124 / Barrel",
            "3. Private Petrol Bunks Face Dry Pumps & Working-Capital Crunch",
            "4. Lorry & Bus Diesel Freight Costs Jump +30%",
            "5. Every Grocery, Milk Packet & Medicine Becomes Costlier"
        ],
        "gold_change": "+19.2% (All-Time High Safe-Haven Spike)",
        "nifty_change": "-16.4% (Aviation, Paint, Tyre & Logistics Crash)",
        "at_risk": [
            "Private Petrol Bunk Owners (Credit freeze & supply rationing)",
            "Common Man & Housewives (Household monthly budget jumps ₹4,500+)",
            "Small Logistics & Delivery Entrepreneurs",
            "Farmers relying on diesel water pumps & tractors"
        ],
        "prevention_plan": "Accelerate EV/solar transition for commercial fleets; households hedge inflation with gold ETFs and essential pantry stocking."
    },
    "Global AI Automation & Tech Export Tariff Shock": {
        "headline": "CRISIS ALERT: Autonomous AI Agents Replace 35% of Outsourced IT & BPO Contracts",
        "origin_story": (
            "US and European enterprises abruptly cancel traditional manual testing, L1 support, and basic coding contracts "
            "in favor of autonomous AI pipelines, triggering immediate hiring freezes across Chennai, Bengaluru, and Hyderabad."
        ),
        "chain_steps": [
            "1. Fortune 500 Cuts Outsourced Manual IT Budgets by 35%",
            "2. Indian IT Giants Freeze Campus Onboarding & Bench Roles",
            "3. OMR Chennai PGs, Cafes & Cab Drivers Lose Daily Customers",
            "4. Home Loan & EMI Defaults Rise Among Unprepared 9-to-5 Staff",
            "5. Only AI-Augmented & Data-Skilled Workers Retain High Salaries"
        ],
        "gold_change": "+8.4% (Currency Depreciation Hedge)",
        "nifty_change": "-9.5% (NIFTY IT Index Drops 22%)",
        "at_risk": [
            "Computer Science Students relying only on basic syntax/theory",
            "9-to-5 Manual QA Testers & L1 Tech Support Employees",
            "Local Businesses around IT Parks (Food courts, hostels, cabs)"
        ],
        "prevention_plan": "Shift immediately from manual coding to AI Agent Orchestration, Data Analytics, and Domain-Specific ML."
    }
}

# Role-Specific Impact Matrix (Page 3)
PERSONA_IMPACTS = {
    "Mobile Retail Shop Owner": {
        "emoji": "📱",
        "primary_threat": "Microprocessor & Neon Gas Export Bans",
        "how_it_hits": (
            "When semiconductor wafers or neon gas face export bans, global brands prioritize flagship phones in US/Europe "
            "and cut budget/mid-range shipments to Tamil Nadu. Your shelf stock dries up while wholesale prices jump."
        ),
        "early_warning_signal": "Taiwan/Korea wafer lead-time crossing 14 weeks or Malacca freight delays.",
        "survival_action": [
            "Stock high-demand display/battery spare parts early (repair revenue booms when new phone prices spike).",
            "Partner with certified refurbished device suppliers to keep ₹8,000–₹15,000 customers buying.",
            "Avoid locking cash in slow-moving accessories; keep liquid cash for fast distributor allotments."
        ]
    },
    "Private Petrol Bunk Owner": {
        "emoji": "⛽",
        "primary_threat": "Middle East Crude Oil Conflicts & Refinery Rationing",
        "how_it_hits": (
            "During Gulf conflicts, oil marketing companies prioritize government/public depots first. Private bunk owners face "
            "delayed tanker dispatches, evaporated dealer margins, and sudden working-capital spikes."
        ),
        "early_warning_signal": "Strait of Hormuz war-risk insurance surcharge or Brent crude crossing $95/bbl.",
        "survival_action": [
            "Maintain underground tank reserves at 85%+ capacity whenever Middle East tension escalates.",
            "Install fast EV charging bays & convenience micro-stores to earn non-fuel margins.",
            "Tighten credit extensions to fleet operators during crude price spikes."
        ]
    },
    "Farmer (Agriculture & Dairy)": {
        "emoji": "🌾",
        "primary_threat": "Red Sea Fertilizer Blockades & Diesel Freight Hikes",
        "how_it_hits": (
            "India imports critical Potash and Phosphate through the Red Sea. A blockade delays DAP/MOP bags right before "
            "sowing season, while higher diesel costs eat into mandi profits."
        ),
        "early_warning_signal": "Red Sea vessel diversions or natural gas spikes in Europe/Middle East.",
        "survival_action": [
            "Pre-book cooperative society fertilizer quotas 30 days ahead of monsoon sowing.",
            "Adopt bio-fertilizers and nano-urea to cut chemical import dependency by 30%.",
            "Use solar-powered irrigation pumps to eliminate diesel price shocks."
        ]
    },
    "Common Man & Housewife": {
        "emoji": "🏠",
        "primary_threat": "Hidden Kitchen Inflation (Edible Oil, Vegetables, LPG & Gold)",
        "how_it_hits": (
            "A ship stuck in the Suez Canal or Black Sea silently adds ₹3,000–₹5,000 to your monthly household expenses "
            "within 3 weeks—affecting cooking oil, pulses, transport, and gold savings."
        ),
        "early_warning_signal": "Container freight index spike or edible oil export duty alerts.",
        "survival_action": [
            "Maintain a smart 3-week pantry buffer of non-perishable staples (oil, dal, grains) when alerts turn Amber.",
            "Avoid panic-buying gold jewellery at peak news headlines; buy in small monthly digital/SIP units.",
            "Track local seasonal produce swaps to beat transport-driven vegetable spikes."
        ]
    },
    "IT Employee & CS Student": {
        "emoji": "💻",
        "primary_threat": "AI Layoffs, Tech Export Restrictions & Cloud Cost Cuts",
        "how_it_hits": (
            "Global economic slowdowns + rapid AI automation mean companies cut routine coding, testing, and support roles "
            "while paying 2x salaries to engineers who can build and audit AI systems."
        ),
        "early_warning_signal": "US tech layoff waves & enterprise AI agent adoption surges.",
        "survival_action": [
            "Stop memorizing boilerplate syntax; master AI workflows, RAG pipelines, and Data Analytics.",
            "Build a 6-month emergency fund (liquid + gold hedge) before lifestyle upgrades.",
            "Create public proof-of-work projects on GitHub solving real business problems."
        ]
    },
    "Doctor & Healthcare Clinic": {
        "emoji": "🩺",
        "primary_threat": "Imported API Drug Ingredients & Medical Device Shortages",
        "how_it_hits": (
            "Over 65% of Active Pharmaceutical Ingredients (APIs) and diagnostic semiconductors travel via international air/sea "
            "cargo. Geopolitical bans cause sudden shortages of antibiotics, stents, and reagents."
        ),
        "early_warning_signal": "Air cargo corridor closures or specialty chemical export restrictions.",
        "survival_action": [
            "Maintain a 45-day buffer of critical emergency drugs and diagnostic consumables.",
            "Keep verified Indian generic/domestic API alternatives mapped for every key prescription."
        ]
    },
    "Young Entrepreneur & Startup": {
        "emoji": "🚀",
        "primary_threat": "Single-Vendor Supply Lock-in & Funding Winter",
        "how_it_hits": (
            "Startups that rely on one imported component, one cloud vendor, or expensive customer acquisition collapse "
            "when currency fluctuates or shipping halts."
        ),
        "early_warning_signal": "USD/INR sharp depreciation or customs clearance delays at Chennai/Mumbai ports.",
        "survival_action": [
            "Audit your Bill of Materials (BOM) to ensure zero single-country dependency.",
            "Build lean, AI-automated operations so your burn rate stays low even during market crashes."
        ]
    }
}

# 2026 Career & Scope Survival Matrix (Page 4)
CAREER_SCOPE_2026 = [
    {
        "field": "Traditional Engineering (Core Mechanical / Civil / General B.E. without Digital Skills)",
        "scope_status": "Low / Declining Scope in 2026",
        "why_at_risk": "Manual CAD drafting, routine site supervision, and legacy manufacturing roles are heavily automated or stagnant in pay.",
        "pivot_roles": [
            "Data Analyst & Supply Chain Analytics Specialist",
            "Machine Learning & Predictive Maintenance Engineer",
            "EV Battery / Semiconductor Process & Digital Twin Engineer"
        ],
        "step_by_step_fix": [
            "Month 1: Master Python, SQL, and PowerBI/Tableau to analyze industrial & business data.",
            "Month 2: Learn Machine Learning fundamentals (Scikit-Learn, forecasting, anomaly detection).",
            "Month 3: Build 2 domain-specific projects (e.g., factory sensor failure prediction or logistics optimization)."
        ]
    },
    {
        "field": "Computer Science Students & Junior Software Developers",
        "scope_status": "High Disruption — Basic Coding Has No Scope",
        "why_at_risk": "AI models generate standard websites, CRUD APIs, and boilerplate code in seconds. Entry-level syntax coders face mass rejection.",
        "pivot_roles": [
            "AI Prompt Engineer & LLM Evaluation / RLHF Trainer",
            "AI Agent & RAG Systems Architect",
            "Cybersecurity & AI Security Auditor"
        ],
        "step_by_step_fix": [
            "Month 1: Master structured Prompt Engineering, LLM evaluation, and multi-agent workflows.",
            "Month 2: Learn vector databases, API integration, and real-time data pipelines.",
            "Month 3: Ship full-stack AI applications that solve real local business problems."
        ]
    },
    {
        "field": "9-to-5 BPO, Customer Support & Data Entry Workers",
        "scope_status": "Critical Risk — 70% Automation by Voice/Chat AI",
        "why_at_risk": "Multilingual AI voice agents now handle routine banking, telecom, and retail tickets at 1/10th the cost.",
        "pivot_roles": [
            "AI Training Data Annotator & Quality Auditor (Human-in-the-Loop)",
            "Customer Success & Escalation Resolution Specialist",
            "No-Code CRM & Business Operations Coordinator"
        ],
        "step_by_step_fix": [
            "Week 1–2: Learn AI-assisted productivity tools, CRM workflows, and prompt-based quality auditing.",
            "Week 3–4: Register on verified AI trainer/evaluator platforms and upskill in consultative client handling."
        ]
    },
    {
        "field": "Traditional Retail Shopkeepers & Small Traders",
        "scope_status": "Squeezed by Quick-Commerce & Supply Shocks",
        "why_at_risk": "10-minute delivery apps and sudden wholesale price hikes erode walk-in footfall and thin margins.",
        "pivot_roles": [
            "Hyperlocal WhatsApp + ONDC Digital Merchant",
            "Smart Inventory & Margin-Protected Micro-Distributor"
        ],
        "step_by_step_fix": [
            "Step 1: List your store on ONDC and set up automated WhatsApp ordering for loyal neighborhood families.",
            "Step 2: Use demand forecasting to stock high-margin essentials ahead of supply chain price spikes."
        ]
    }
]
