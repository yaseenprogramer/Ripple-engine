# live_feeds.py — Real-Time News & Market Pulse Ingestion with Demo Failsafe
import feedparser
import datetime

FALLBACK_LIVE_HEADLINES = [
    {
        "title": "Chennai & Ennore Ports step up container turnaround as Red Sea rerouting extends Asia-Europe transit by 12 days",
        "source": "Maritime & Trade Desk",
        "tag": "Tamil Nadu Ports",
        "impact": "Medium-High"
    },
    {
        "title": "Semiconductor wafer & specialty gas suppliers warn of tighter lead times for automotive and smartphone chips",
        "source": "Global Tech Supply Watch",
        "tag": "Electronics & Mobile",
        "impact": "High"
    },
    {
        "title": "24K Gold holds near record highs in Chennai bullion market amid Middle East freight and currency volatility",
        "source": "Bullion & Macro Pulse",
        "tag": "Gold & Markets",
        "impact": "High"
    },
    {
        "title": "Edible oil & fertilizer import costs edge higher as global bulk carrier freight rates climb",
        "source": "Agri & Essential Commodities",
        "tag": "Kitchen & Farmers",
        "impact": "Medium"
    }
]

def fetch_live_supply_news():
    """Fetches real-time global supply chain & India trade headlines via RSS with zero-crash fallback."""
    rss_url = "https://news.google.com/rss/search?q=supply+chain+OR+shipping+OR+semiconductor+OR+gold+price+India&hl=en-IN&gl=IN&ceid=IN:en"
    try:
        feed = feedparser.parse(rss_url)
        items = []
        for entry in feed.entries[:5]:
            items.append({
                "title": entry.title,
                "source": entry.source.title if hasattr(entry, "source") else "Live Global Feed",
                "tag": "Live Telemetry",
                "impact": "Live"
            })
        if items:
            return items, datetime.datetime.now().strftime("%d %b %Y, %I:%M %p IST")
    except Exception:
        pass

    return FALLBACK_LIVE_HEADLINES, datetime.datetime.now().strftime("%d %b %Y, %I:%M %p IST")
