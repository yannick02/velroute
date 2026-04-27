"""Results screen: filter sidebar + Switzerland map + destination cards."""
import streamlit as st
from data import DESTINATIONS, DISCIPLINES, Destination, score_color
from components import (
    card_stacked_html, card_horizontal_html, discipline_pill,
    weather_chip_html, sbb_summary_html, score_breakdown_html,
    switzerland_map_svg, icon,
)


def _parse_travel_minutes(s: str) -> int:
    """Parse SBB duration string like '48 min' or '2h 18' to minutes."""
    s = s.strip()
    if "h" in s:
        parts = s.split("h")
        hours = int(parts[0].strip())
        mins = int(parts[1].strip()) if parts[1].strip() else 0
        return hours * 60 + mins
    if "min" in s:
        return int(s.replace("min", "").strip())
    return 999


def render_filter_sidebar(filters: dict) -> dict:
    updated = dict(filters)

    st.markdown("""<div style="display:flex;align-items:center;gap:8px;margin-bottom:4px;">
  <span style="font-size:12px;color:var(--stone-600);font-weight:600;letter-spacing:0.4px;text-transform:uppercase;">Filter</span>
</div>""", unsafe_allow_html=True)

    # Disziplin
    st.markdown('<div class="vr-filter-group-title" style="margin-top:12px;">Disziplin</div>', unsafe_allow_html=True)
    new_discs = list(filters["disciplines"])
    for did, d in DISCIPLINES.items():
        c = d["color"]
        checked = did in new_discs
        val = st.checkbox(d["label"], value=checked, key=f"filter_disc_{did}")
        if val and did not in new_discs:
            new_discs.append(did)
        elif not val and did in new_discs:
            new_discs.remove(did)
    updated["disciplines"] = new_discs
    st.markdown('<hr style="border:none;border-top:1px solid var(--stone-200);margin:12px 0;"/>', unsafe_allow_html=True)

    # Reisezeit ÖV
    st.markdown('<div class="vr-filter-group-title">Reisezeit ÖV</div>', unsafe_allow_html=True)
    travel_max = st.slider("Max. Reisezeit (min)", min_value=30, max_value=300, step=15,
                           value=filters["travelMax"], key="filter_travel",
                           label_visibility="collapsed")
    m = travel_max
    display = f"{m} min" if m < 60 else (f"{m//60} h" if m % 60 == 0 else f"{m//60} h {m%60} min")
    st.markdown(f'<div style="font-size:12px;color:var(--stone-600);margin-top:-8px;">Max: <b>{display}</b></div>',
                unsafe_allow_html=True)
    updated["travelMax"] = travel_max
    st.markdown('<hr style="border:none;border-top:1px solid var(--stone-200);margin:12px 0;"/>', unsafe_allow_html=True)

    # Distanz
    st.markdown('<div class="vr-filter-group-title">Distanz</div>', unsafe_allow_html=True)
    dist_min, dist_max = st.slider("Distanz (km)", min_value=0, max_value=200, step=5,
                                   value=(filters["distMin"], filters["distMax"]),
                                   key="filter_dist", label_visibility="collapsed")
    st.markdown(f'<div style="font-size:12px;color:var(--stone-600);margin-top:-8px;">{dist_min}–{dist_max} km</div>',
                unsafe_allow_html=True)
    updated["distMin"] = dist_min
    updated["distMax"] = dist_max
    st.markdown('<hr style="border:none;border-top:1px solid var(--stone-200);margin:12px 0;"/>', unsafe_allow_html=True)

    # Schwierigkeit
    st.markdown('<div class="vr-filter-group-title">Schwierigkeit</div>', unsafe_allow_html=True)
    new_diffs = list(filters["difficulties"])
    for lvl in ["Einfach", "Mittel", "Anspruchsvoll"]:
        val = st.checkbox(lvl, value=lvl in new_diffs, key=f"filter_diff_{lvl}")
        if val and lvl not in new_diffs:
            new_diffs.append(lvl)
        elif not val and lvl in new_diffs:
            new_diffs.remove(lvl)
    updated["difficulties"] = new_diffs
    st.markdown('<hr style="border:none;border-top:1px solid var(--stone-200);margin:12px 0;"/>', unsafe_allow_html=True)

    # Mindest-Score
    st.markdown('<div class="vr-filter-group-title">Mindest-Score</div>', unsafe_allow_html=True)
    score_min = st.slider("Mindest-Score", min_value=0, max_value=100, step=5,
                          value=filters["scoreMin"], key="filter_score",
                          label_visibility="collapsed")
    st.markdown(f'<div style="font-size:12px;color:var(--stone-600);margin-top:-8px;">Min: <b>{score_min}</b></div>',
                unsafe_allow_html=True)
    updated["scoreMin"] = score_min

    return updated


def render_sort_bar(sort: str, count: int) -> str:
    st.markdown(f"""<div style="display:flex;align-items:center;justify-content:space-between;padding:0 0 16px;font-family:var(--font);">
  <div>
    <h2 style="margin:0;font-size:22px;font-weight:700;color:var(--stone-900);letter-spacing:-0.3px;">{count} Destinationen für dich</h2>
    <div style="font-size:13px;color:var(--stone-600);margin-top:4px;">Sortiert nach Score · Bern → ganze Schweiz · Sa, 12. April · Abfahrt 09:00</div>
  </div>
</div>""", unsafe_allow_html=True)

    cols = st.columns([1, 1, 1, 4])
    sort_opts = [("score", "Score"), ("travel", "Reisezeit"), ("distance", "Distanz")]
    new_sort = sort
    for i, (sid, label) in enumerate(sort_opts):
        with cols[i]:
            active = sort == sid
            if st.button(label, key=f"sort_{sid}",
                         type="primary" if active else "secondary",
                         use_container_width=True):
                new_sort = sid
    return new_sort


def render_results(destinations: list[Destination], card_variant: str, on_pick) -> None:
    if "filters" not in st.session_state:
        st.session_state.filters = {
            "disciplines": ["road", "gravel", "mtb"],
            "travelMax": 240,
            "distMin": 0,
            "distMax": 200,
            "difficulties": ["Einfach", "Mittel", "Anspruchsvoll"],
            "scoreMin": 0,
        }
    if "sort" not in st.session_state:
        st.session_state.sort = "score"
    if "score_open_id" not in st.session_state:
        st.session_state.score_open_id = None

    # 3-column layout: sidebar | map | cards
    col_filter, col_map, col_cards = st.columns([1.1, 1.8, 2])

    # ── Filter sidebar ──────────────────────────────────────────
    with col_filter:
        st.markdown("""<div style="background:#fff;border-right:1px solid var(--stone-200);
padding:24px 16px 32px;min-height:calc(100vh - 64px);font-family:var(--font);">""",
                    unsafe_allow_html=True)
        st.session_state.filters = render_filter_sidebar(st.session_state.filters)
        st.markdown("</div>", unsafe_allow_html=True)

    # Apply filters
    filters = st.session_state.filters
    filtered = [
        d for d in destinations
        if d.discipline in filters["disciplines"]
        and filters["distMin"] <= d.distance_km <= filters["distMax"]
        and d.difficulty in filters["difficulties"]
        and d.score >= filters["scoreMin"]
        and _parse_travel_minutes(d.sbb.duration) <= filters["travelMax"]
    ]
    if st.session_state.sort == "score":
        filtered.sort(key=lambda d: d.score, reverse=True)
    elif st.session_state.sort == "distance":
        filtered.sort(key=lambda d: d.distance_km)
    elif st.session_state.sort == "travel":
        filtered.sort(key=lambda d: _parse_travel_minutes(d.sbb.duration))

    # ── Map ─────────────────────────────────────────────────────
    with col_map:
        st.markdown("""<div style="position:sticky;top:64px;height:calc(100vh - 64px);
background:linear-gradient(180deg,#E8EFE2 0%,#D8E5D0 100%);
border-right:1px solid var(--stone-200);overflow:hidden;position:relative;">""",
                    unsafe_allow_html=True)

        map_svg = switzerland_map_svg(filtered)
        st.markdown(f"""<div style="position:relative;height:calc(100vh - 64px);">
{map_svg}
<div style="position:absolute;top:16px;left:16px;padding:10px 14px;
background:rgba(255,255,255,0.95);border-radius:10px;font-size:11.5px;
color:var(--stone-900);font-weight:500;line-height:1.7;
box-shadow:0 2px 8px rgba(44,44,42,0.10);border:1px solid var(--stone-200);font-family:var(--font);">
  <div style="font-size:10.5px;font-weight:700;color:var(--stone-600);letter-spacing:0.4px;text-transform:uppercase;margin-bottom:6px;">Karte</div>
  <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
    <span style="width:10px;height:10px;border-radius:999px;background:var(--forest);border:2px solid #fff;outline:1px solid var(--stone-400);display:inline-block;"></span>
    Standort
  </div>
  <div style="display:flex;align-items:center;gap:6px;margin-bottom:4px;">
    <svg width="20" height="4"><line x1="0" y1="2" x2="20" y2="2" stroke="#EB0000" stroke-width="1.5" stroke-dasharray="3 2"/></svg>
    SBB-Verbindung
  </div>
  <div style="display:flex;align-items:center;gap:6px;">
    <span style="width:8px;height:8px;border-radius:999px;background:#fff;border:1.5px solid #EB0000;display:inline-block;"></span>
    Umsteige-Hub
  </div>
</div>
<div style="position:absolute;bottom:16px;left:16px;padding:6px 12px;
background:rgba(255,255,255,0.92);border-radius:8px;font-size:10.5px;
color:var(--stone-600);font-weight:500;font-family:var(--font);">
  Schweiz · ÖV-Verbindungen ab Bern HB · Daten illustrativ
</div>
</div>""", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # ── Card list ────────────────────────────────────────────────
    with col_cards:
        st.markdown('<div style="padding:24px 28px 48px;font-family:var(--font);">', unsafe_allow_html=True)

        # Sort bar
        new_sort = render_sort_bar(st.session_state.sort, len(filtered))
        if new_sort != st.session_state.sort:
            st.session_state.sort = new_sort
            st.rerun()

        if not filtered:
            st.markdown("""<div style="text-align:center;padding:60px 20px;color:var(--stone-600);">
<div style="font-size:40px;margin-bottom:16px;">🔍</div>
<div style="font-size:18px;font-weight:700;color:var(--stone-900);margin-bottom:8px;">Keine Destinationen gefunden</div>
<div style="font-size:14px;">Passe die Filter an, um mehr Ergebnisse zu sehen.</div>
</div>""", unsafe_allow_html=True)
        else:
            if card_variant == "horizontal":
                for d in filtered:
                    st.markdown(card_horizontal_html(d), unsafe_allow_html=True)
                    c1, c2 = st.columns([3, 1])
                    with c2:
                        if st.button("Details →", key=f"res_pick_{d.id}", use_container_width=True):
                            on_pick(d)

                    # Score breakdown expander
                    with st.expander(f"Score-Details: {d.name} ({d.score})", expanded=False):
                        st.markdown(score_breakdown_html(d), unsafe_allow_html=True)
                    st.markdown('<div style="height:12px;"></div>', unsafe_allow_html=True)
            else:
                # Stacked: 2 columns
                pairs = [filtered[i:i+2] for i in range(0, len(filtered), 2)]
                for pair in pairs:
                    cols = st.columns(2, gap="medium")
                    for j, d in enumerate(pair):
                        with cols[j]:
                            st.markdown(card_stacked_html(d), unsafe_allow_html=True)
                            if st.button("Details →", key=f"res_pick_{d.id}", use_container_width=True):
                                on_pick(d)
                            with st.expander(f"Score: {d.score}", expanded=False):
                                st.markdown(score_breakdown_html(d), unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
