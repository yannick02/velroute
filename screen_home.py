"""Home / Discover screen for VeloRoute."""
import streamlit as st
from data import DESTINATIONS, DISCIPLINES, Destination
from components import discipline_pill, trend_card_html, score_color

HERO_IMG = "https://images.unsplash.com/photo-1502786129293-79981df4e689?w=2000&q=80"


# ── CSS injected once per screen render ─────────────────────────────
HERO_CSS = f"""
<style>
/* Hero background on main area when on home screen */
section[data-testid="stMain"] > div:first-child > div:first-child {{
    background-image:
        linear-gradient(180deg, rgba(46,99,55,0.60) 0%, rgba(46,99,55,0.25) 45%, rgba(0,0,0,0) 70%),
        url({HERO_IMG});
    background-size: cover;
    background-position: center top;
    min-height: 620px;
    margin: 0;
    padding: 0;
}}

/* Make the block container flush so the image fills edge-to-edge */
section[data-testid="stMain"] .block-container {{
    padding-left: 0 !important;
    padding-right: 0 !important;
    padding-top: 0 !important;
    max-width: 100% !important;
}}

/* Discipline / level button overrides — reset Streamlit defaults */
.disc-btn-wrap button, .level-btn-wrap button {{
    border: none !important;
    background: transparent !important;
    color: transparent !important;
    position: absolute !important;
    inset: 0 !important;
    width: 100% !important;
    height: 100% !important;
    cursor: pointer !important;
    z-index: 2 !important;
    padding: 0 !important;
    box-shadow: none !important;
}}
.disc-btn-wrap, .level-btn-wrap {{
    position: relative !important;
    width: 100% !important;
}}
</style>
"""


def _format_travel(val: str | int) -> str:
    m = int(val)
    if m < 60:
        return f"{m} min"
    h, r = divmod(m, 60)
    return f"{h} h" if r == 0 else f"{h} h {r} min"


def _discipline_selector(current: str, key_prefix: str) -> str:
    """3-column discipline selector. Returns the newly selected id or current."""
    items = [
        ("road",   "🚴 Rennrad",      "#3A7D44"),
        ("gravel", "🚲 Gravel",       "#E07B39"),
        ("mtb",    "🚵 Mountainbike", "#4A9EBC"),
    ]
    selected = current
    cols = st.columns(3, gap="small")
    for i, (did, label, color) in enumerate(items):
        with cols[i]:
            active = current == did
            border = f"2px solid {color}" if active else "1.5px solid #EAE8E2"
            bg     = f"color-mix(in srgb, {color} 10%, white)" if active else "#fff"
            tc     = "#2C2C2A" if active else "#5F5E5A"
            st.markdown(f"""
<div style="padding:10px 8px;border-radius:10px;border:{border};background:{bg};
text-align:center;font-family:var(--font);margin-bottom:4px;pointer-events:none;
user-select:none;">
  <div style="font-size:18px;margin-bottom:4px;">{label.split()[0]}</div>
  <span style="font-size:12px;font-weight:600;color:{tc};">{label.split(' ',1)[1]}</span>
</div>""", unsafe_allow_html=True)
            if st.button(label.split(' ', 1)[1], key=f"{key_prefix}_disc_{did}",
                         use_container_width=True,
                         type="primary" if active else "secondary"):
                selected = did
    return selected


def _level_selector(current: str, key_prefix: str) -> str:
    """3-column level selector. Returns the selected level id or current."""
    items = [
        ("anfaenger", "Anfänger",  "≤ 30 km"),
        ("mittel",    "Mittel",    "30–60 km"),
        ("profi",     "Profi",     "60+ km"),
    ]
    selected = current
    cols = st.columns(3, gap="small")
    for i, (lid, label, sub) in enumerate(items):
        with cols[i]:
            active = current == lid
            border = "2px solid #3A7D44" if active else "1.5px solid #EAE8E2"
            bg     = "#F0F7F1" if active else "#fff"
            tc     = "#2E6337" if active else "#2C2C2A"
            st.markdown(f"""
<div style="padding:12px 10px;border-radius:12px;border:{border};background:{bg};
text-align:left;font-family:var(--font);margin-bottom:4px;pointer-events:none;
user-select:none;">
  <div style="font-size:13px;font-weight:600;color:{tc};">{label}</div>
  <div style="font-size:11px;color:#5F5E5A;font-weight:500;">{sub}</div>
</div>""", unsafe_allow_html=True)
            if st.button(label, key=f"{key_prefix}_level_{lid}",
                         use_container_width=True,
                         type="primary" if active else "secondary"):
                selected = lid
    return selected


def _plan_form(form: dict, key_prefix: str) -> tuple[dict, bool]:
    """Render the tour planner form. Returns (updated_form, submitted)."""
    updated = dict(form)

    st.markdown('<div style="font-size:11px;font-weight:600;color:#5F5E5A;letter-spacing:0.3px;text-transform:uppercase;margin-bottom:4px;">Standort</div>', unsafe_allow_html=True)
    loc = st.text_input("Standort", value=form["location"],
                        label_visibility="collapsed",
                        placeholder="Dein aktueller Standort",
                        key=f"{key_prefix}_location")
    updated["location"] = loc

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div style="font-size:11px;font-weight:600;color:#5F5E5A;letter-spacing:0.3px;text-transform:uppercase;margin-bottom:4px;">Datum</div>', unsafe_allow_html=True)
        updated["date"] = st.text_input("Datum", value=form["date"],
                                        label_visibility="collapsed",
                                        key=f"{key_prefix}_date")
    with c2:
        st.markdown('<div style="font-size:11px;font-weight:600;color:#5F5E5A;letter-spacing:0.3px;text-transform:uppercase;margin-bottom:4px;">Abfahrt</div>', unsafe_allow_html=True)
        updated["time"] = st.text_input("Abfahrt", value=form["time"],
                                        label_visibility="collapsed",
                                        key=f"{key_prefix}_time")

    # Travel time slider
    travel_val = int(form.get("maxTravel", 120))
    st.markdown(
        f'<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2px;">'
        f'<span style="font-size:11px;font-weight:600;color:#5F5E5A;letter-spacing:0.3px;text-transform:uppercase;">Max. Reisezeit</span>'
        f'<span style="font-size:13px;font-weight:700;color:#2E6337;">{_format_travel(travel_val)} mit ÖV</span>'
        f'</div>',
        unsafe_allow_html=True,
    )
    travel = st.slider("Max. Reisezeit", min_value=30, max_value=300, step=15,
                       value=travel_val, label_visibility="collapsed",
                       key=f"{key_prefix}_travel")
    st.markdown(
        '<div style="display:flex;justify-content:space-between;font-size:10px;color:#5F5E5A;margin-top:-10px;">'
        '<span>30 min</span><span>2 h</span><span>5 h</span></div>',
        unsafe_allow_html=True,
    )
    updated["maxTravel"] = str(travel)

    # Discipline
    st.markdown('<div style="font-size:11px;font-weight:600;color:#5F5E5A;letter-spacing:0.3px;text-transform:uppercase;margin:8px 0 4px;">Disziplin</div>', unsafe_allow_html=True)
    new_disc = _discipline_selector(form.get("discipline", "road"), key_prefix)
    if new_disc != form.get("discipline"):
        updated["discipline"] = new_disc

    # Level
    st.markdown('<div style="font-size:11px;font-weight:600;color:#5F5E5A;letter-spacing:0.3px;text-transform:uppercase;margin:8px 0 4px;">Erfahrungslevel</div>', unsafe_allow_html=True)
    new_level = _level_selector(form.get("level", "mittel"), key_prefix)
    if new_level != form.get("level"):
        updated["level"] = new_level

    submitted = st.button("🔍  Destinationen finden", key=f"{key_prefix}_submit",
                          use_container_width=True, type="primary")
    return updated, submitted


def _render_hero_overlay(form: dict) -> tuple[dict, bool]:
    # Hero text column (left) — pure HTML over the CSS background
    col_left, col_right = st.columns([1.1, 1], gap="large")

    with col_left:
        st.markdown(f"""
<div style="padding:64px 32px 40px;font-family:var(--font);color:#fff;">
  <div style="display:inline-flex;align-items:center;gap:8px;padding:6px 14px;border-radius:999px;
  background:rgba(255,255,255,0.18);backdrop-filter:blur(8px);font-size:12px;font-weight:600;
  letter-spacing:0.4px;margin-bottom:24px;border:1px solid rgba(255,255,255,0.3);">
    <span style="width:6px;height:6px;border-radius:999px;background:#fff;display:inline-block;"></span>
    DEINE NÄCHSTE TOUR · SCHWEIZ
  </div>
  <h1 style="margin:0;font-size:50px;font-weight:700;line-height:1.05;letter-spacing:-1px;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,0.3);">
    Deine Velotour.<br/>
    <span style="font-style:italic;font-weight:500;opacity:0.9;">Perfekt geplant.</span>
  </h1>
  <p style="margin-top:18px;font-size:16px;line-height:1.6;color:rgba(255,255,255,0.92);max-width:420px;">
    Wir kombinieren ÖV-Verbindung, Wetterprognose zur Ankunft
    und passende Routen zu einem persönlichen Score.
  </p>
  <div style="display:flex;gap:10px;margin-top:24px;">
    {''.join(f'<span style="padding:6px 14px;border-radius:999px;background:rgba(255,255,255,0.15);color:#fff;font-size:13px;font-weight:600;border:1px solid rgba(255,255,255,0.3);">{l}</span>' for l in ["🚴 Rennrad","🚲 Gravel","🚵 MTB"])}
  </div>
  <div style="display:flex;gap:28px;margin-top:48px;">
    {''.join(f'<div><div style="font-size:28px;font-weight:700;">{n}</div><div style="font-size:11px;color:rgba(255,255,255,0.75);font-weight:500;letter-spacing:0.3px;text-transform:uppercase;">{l}</div></div>' for n,l in [("248","Routen"),("26","Kantone"),("5 min","SBB-Cache")])}
  </div>
</div>""", unsafe_allow_html=True)

    with col_right:
        st.markdown("""<div style="background:#fff;border-radius:16px;padding:24px 24px 8px;
box-shadow:0 24px 60px rgba(44,44,42,0.28);border:1px solid rgba(255,255,255,0.6);
margin:56px 24px 0 0;">
<div style="font-size:11px;color:#3A7D44;font-weight:600;letter-spacing:0.5px;text-transform:uppercase;">Tourenplaner</div>
<h2 style="margin:4px 0 16px;font-size:20px;font-weight:700;color:#2C2C2A;letter-spacing:-0.3px;">Wohin heute?</h2>
</div>""", unsafe_allow_html=True)
        updated_form, submitted = _plan_form(form, "overlay")
    return updated_form, submitted


def _render_hero_split(form: dict) -> tuple[dict, bool]:
    st.markdown('<div style="padding:48px 32px 0;">', unsafe_allow_html=True)
    col_left, col_right = st.columns([1, 1], gap="large")
    with col_left:
        st.markdown("""<div style="background:#fff;border-radius:18px;padding:36px 36px 16px;
border:1px solid #EAE8E2;box-shadow:0 1px 2px rgba(44,44,42,0.04),0 8px 24px rgba(44,44,42,0.06);">
<div style="display:inline-flex;align-items:center;gap:8px;padding:5px 12px;border-radius:999px;
background:#F0F7F1;color:#2E6337;font-size:11px;font-weight:600;letter-spacing:0.4px;border:1px solid #C8E6CB;">
  <span style="width:6px;height:6px;border-radius:999px;background:#3A7D44;display:inline-block;"></span>
  HEUTE · 12. APRIL · BERN
</div>
<h1 style="margin:20px 0 0;font-size:44px;font-weight:700;line-height:1.05;letter-spacing:-1px;color:#2C2C2A;">
  Deine Velotour.<br/>
  <span style="color:#3A7D44;font-style:italic;font-weight:600;">Perfekt geplant.</span>
</h1>
<p style="margin-top:14px;font-size:15px;line-height:1.55;color:#5F5E5A;max-width:400px;">
  ÖV, Wetter und Route — kombiniert zu einem Score, der zu dir und deinem Tag passt.
</p>
</div>""", unsafe_allow_html=True)
        updated_form, submitted = _plan_form(form, "split")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown(f"""<div style="border-radius:18px;overflow:hidden;
background-image:url({HERO_IMG});background-size:cover;background-position:center;min-height:560px;position:relative;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(46,99,55,0.10) 0%,rgba(46,99,55,0.60) 100%);"></div>
  <div style="position:absolute;left:24px;right:24px;bottom:24px;color:#fff;">
    <div style="font-size:11px;font-weight:600;letter-spacing:0.5px;text-transform:uppercase;opacity:0.85;">Heute aktiv</div>
    <div style="margin-top:6px;font-size:22px;font-weight:700;letter-spacing:-0.3px;">Lavaux · Genfersee</div>
    <div style="margin-top:12px;display:flex;gap:8px;flex-wrap:wrap;">
      <span style="padding:5px 12px;border-radius:999px;background:rgba(255,255,255,0.18);color:#fff;font-size:12px;font-weight:600;border:1px solid rgba(255,255,255,0.28);">☀️ 22°</span>
      <span style="padding:5px 12px;border-radius:999px;background:rgba(255,255,255,0.18);color:#fff;font-size:12px;font-weight:600;border:1px solid rgba(255,255,255,0.28);">🚆 48 min</span>
      <span style="padding:5px 12px;border-radius:999px;background:rgba(255,255,255,0.95);color:#2E6337;font-size:12px;font-weight:600;">Score 92</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
    return updated_form, submitted


def _render_trending(destinations: list[Destination], on_pick) -> None:
    st.markdown("""<div style="padding:40px 32px 24px;">
<div style="font-size:12px;color:#3A7D44;font-weight:600;letter-spacing:0.5px;text-transform:uppercase;">Diese Woche beliebt</div>
<h2 style="margin:4px 0 20px;font-size:26px;font-weight:700;color:#2C2C2A;letter-spacing:-0.4px;">Trending Destinationen</h2>
</div>""", unsafe_allow_html=True)

    cols = st.columns(4, gap="medium")
    for i, d in enumerate(destinations[:4]):
        with cols[i]:
            st.markdown(trend_card_html(d), unsafe_allow_html=True)
            if st.button(f"→ {d.name}", key=f"trend_{d.id}", use_container_width=True):
                on_pick(d)

    st.markdown("</div>", unsafe_allow_html=True)


def render_home(form: dict, hero_variant: str, on_submit, on_pick) -> dict:
    # Inject hero background CSS
    st.markdown(HERO_CSS, unsafe_allow_html=True)

    if hero_variant == "split":
        updated_form, submitted = _render_hero_split(form)
    else:
        updated_form, submitted = _render_hero_overlay(form)

    if submitted:
        on_submit()
        return updated_form

    _render_trending(DESTINATIONS, on_pick)
    return updated_form
