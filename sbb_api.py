"""SBB Open Transport API integration.

Uses the free, unauthenticated Swiss transport API at transport.opendata.ch.
Results are cached for 5 minutes per Streamlit session.
"""
import requests
import streamlit as st
from datetime import date, datetime, timezone


BASE_URL = "https://transport.opendata.ch/v1"

# Nearest train station for each destination
DEST_STATIONS: dict[str, str] = {
    "lavaux":      "Cully",
    "emmental":    "Burgdorf",
    "lenzerheide": "Lenzerheide/Lai",
    "aare":        "Münsingen",
    "engadin":     "St. Moritz",
    "jura":        "Saignelégier",
}


def _parse_duration(raw: str) -> str:
    """Convert API duration '00d01:48:00' → '1h 48 min'."""
    try:
        # Format is "NNdHH:MM:SS"
        if "d" in raw:
            _, rest = raw.split("d")
        else:
            rest = raw
        parts = rest.split(":")
        h, m = int(parts[0]), int(parts[1])
        if h == 0:
            return f"{m} min"
        if m == 0:
            return f"{h} h"
        return f"{h}h {m} min"
    except Exception:
        return raw


def _format_time(iso: str) -> str:
    """Extract HH:MM from an ISO timestamp string."""
    try:
        # e.g. "2025-04-12T09:12:00+0200"
        dt = datetime.fromisoformat(iso.replace("+0200", "+02:00").replace("+0100", "+01:00"))
        return dt.strftime("%H:%M")
    except Exception:
        return iso[11:16] if len(iso) >= 16 else iso


@st.cache_data(ttl=300, show_spinner=False)
def fetch_connection(
    origin: str,
    dest_id: str,
    travel_date: str | None = None,
    departure_time: str = "08:00",
) -> dict | None:
    """Fetch the next SBB connection from origin to a destination.

    Returns a dict with keys: departure, arrival, duration, transfers, station.
    Returns None on API failure (falls back to mock data in caller).
    """
    station = DEST_STATIONS.get(dest_id)
    if not station:
        return None

    if travel_date is None:
        travel_date = date.today().strftime("%Y-%m-%d")

    try:
        resp = requests.get(
            f"{BASE_URL}/connections",
            params={
                "from": origin,
                "to": station,
                "date": travel_date,
                "time": departure_time,
                "limit": 1,
                "fields[]": [
                    "connections/from/departure",
                    "connections/to/arrival",
                    "connections/duration",
                    "connections/transfers",
                ],
            },
            timeout=6,
        )
        resp.raise_for_status()
        data = resp.json()
        connections = data.get("connections") or []
        if not connections:
            return None

        conn = connections[0]
        departure_raw = (conn.get("from") or {}).get("departure", "")
        arrival_raw = (conn.get("to") or {}).get("arrival", "")
        duration_raw = conn.get("duration", "")
        transfers = int(conn.get("transfers", 0))

        return {
            "departure": _format_time(departure_raw),
            "arrival":   _format_time(arrival_raw),
            "duration":  _parse_duration(duration_raw),
            "transfers": transfers,
            "station":   station,
        }
    except Exception:
        return None


def enrich_destinations(destinations: list, origin: str = "Bern HB") -> list:
    """Return destinations with SBB data merged in (live or fallback mock)."""
    enriched = []
    today = date.today().strftime("%Y-%m-%d")
    for d in destinations:
        live = fetch_connection(origin, d.id, today, "08:00")
        if live:
            from dataclasses import replace
            from data import SBBConnection
            new_sbb = SBBConnection(
                duration=live["duration"],
                transfers=live["transfers"],
                departure=live["departure"],
                arrival=live["arrival"],
            )
            enriched.append(replace(d, sbb=new_sbb, arrival=live["arrival"]))
        else:
            enriched.append(d)
    return enriched
