"""Home / Discover screen for VeloRoute."""
import streamlit as st
from data import DESTINATIONS, DISCIPLINES, Destination
from components import discipline_pill, trend_card_html, icon


HERO_IMG = "https://images.unsplash.com/photo-1502786129293-79981df4e689?w=2000&q=80"


def _level_chips(current: str) -> str | None:
    items = [
        ("anfaenger", "Anfänger",  "≤ 30 km"),
        ("mittel",    "Mittel",    "30–60 km"),
        ("profi",     "Profi",     "60+ km"),
    ]
    cols = st.columns(3)
    for i, (lid, label, sub) in enumerate(items):
        with cols[i]:
            active = current == lid
            border = "2px solid var(--forest)" if active else "1.5px solid var(--stone-200)"
            bg = "var(--forest-pale)" if active else "#fff"
            tc = "var(--forest-dark)" if active else "var(--stone-900)"
            st.markdown(f"""<div style="padding:12px 14px;border-radius:12px;border:{border};
background:{bg};text-align:left;cursor:pointer;min-height:60px;font-family:var(--font);">
  <div style="font-size:14px;font-weight:600;color:{tc};">{label}</div>
  <div style="font-size:11.5px;color:var(--stone-600);font-weight:500;">{sub}</div>
</div>""", unsafe_allow_html=True)
            if st.button(label, key=f"level_{lid}_btn", use_container_width=True,
                         help=f"Level: {label}"):
                return lid
    return None


def _discipline_selector_dense(current: str) -> str | None:
    items = list(DISCIPLINES.items())
    cols = st.columns(3)
    for i, (did, d) in enumerate(items):
        with cols[i]:
            active = current == did
            c = d["color"]
            border = f"2px solid {c}" if active else "1.5px solid var(--stone-200)"
            bg = f"color-mix(in srgb, {c} 8%, white)" if active else "#fff"
            icon_bg = c if active else f"color-mix(in srgb, {c} 14%, white)"
            icon_color = "#fff" if active else c
            label = d["label"]
            st.markdown(f"""<div style="padding:10px 8px;border-radius:10px;border:{border};
background:{bg};text-align:center;display:flex;flex-direction:column;align-items:center;gap:6px;
min-width:0;font-family:var(--font);">
  <div style="width:28px;height:28px;border-radius:8px;background:{icon_bg};display:grid;place-items:center;">
    <span style="font-size:16px;">{"🚴" if did=="road" else "🚵" if did=="mtb" else "🚲"}</span>
  </div>
  <span style="font-size:11.5px;font-weight:600;color:var(--stone-900);text-align:center;">{label}</span>
</div>""", unsafe_allow_html=True)
            if st.button(label, key=f"disc_{did}_dense_btn", use_container_width=True):
                return did
    return None


def _plan_form(form: dict, dense: bool = False) -> dict:
    gap = 14 if dense else 18
    updated = dict(form)

    st.markdown('<div class="vr-label">Standort</div>', unsafe_allow_html=True)
    loc = st.text_input("Standort", value=form["location"], label_visibility="collapsed",
                        placeholder="Dein aktueller Standort", key="form_location")
    updated["location"] = loc

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="vr-label">Datum</div>', unsafe_allow_html=True)
        date_val = st.text_input("Datum", value=form["date"], label_visibility="collapsed",
                                 key="form_date")
        updated["date"] = date_val
    with c2:
        st.markdown('<div class="vr-label">Abfahrt</div>', unsafe_allow_html=True)
        time_val = st.text_input("Abfahrt", value=form["time"], label_visibility="collapsed",
                                 key="form_time")
        updated["time"] = time_val

    # Max travel time slider
    st.markdown('<div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px;">'
                '<span class="vr-label" style="margin:0;">Max. Reisezeit</span>'
                f'<span style="font-size:14px;font-weight:700;color:var(--forest-dark);">'
                f'{_format_travel(form["maxTravel"])} ÖV</span></div>', unsafe_allow_html=True)
    travel = st.slider("Max. Reisezeit", min_value=30, max_value=300, step=15,
                       value=int(form["maxTravel"]), label_visibility="collapsed",
                       key="form_maxtravel")
    st.markdown('<div style="display:flex;justify-content:space-between;font-size:11px;color:var(--stone-600);font-weight:500;margin-top:-8px;">'
                '<span>30 min</span><span>2 h</span><span>5 h</span></div>', unsafe_allow_html=True)
    updated["maxTravel"] = str(travel)

    # Discipline selector
    st.markdown('<div class="vr-label" style="margin-top:8px;">Disziplin</div>', unsafe_allow_html=True)
    new_disc = _discipline_selector_dense(form["discipline"])
    if new_disc:
        updated["discipline"] = new_disc

    # Level chips
    st.markdown('<div class="vr-label" style="margin-top:8px;">Erfahrungslevel</div>', unsafe_allow_html=True)
    new_level = _level_chips(form["level"])
    if new_level:
        updated["level"] = new_level

    return updated


def _format_travel(val: str | int) -> str:
    m = int(val)
    if m < 60:
        return f"{m} min"
    h, r = divmod(m, 60)
    return f"{h} h" if r == 0 else f"{h} h {r} min"


def render_hero_overlay(form: dict) -> tuple[dict, bool]:
    """Returns (updated_form, submitted)."""
    st.markdown(f"""<div style="position:relative;min-height:620px;overflow:hidden;
background-image:linear-gradient(180deg,rgba(46,99,55,0.55) 0%,rgba(46,99,55,0.25) 40%,rgba(247,245,240,0) 100%),
url({HERO_IMG});background-size:cover;background-position:center;">
</div>""", unsafe_allow_html=True)

    # Hero overlay uses columns for layout
    col_left, col_right = st.columns([1.1, 1], gap="large")
    with col_left:
        st.markdown(f"""
<div style="padding:60px 0 40px 32px;font-family:var(--font);">
  <div style="display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;
  background:rgba(255,255,255,0.18);backdrop-filter:blur(8px);font-size:12px;font-weight:600;
  letter-spacing:0.4px;margin-bottom:28px;border:1px solid rgba(255,255,255,0.3);color:#fff;">
    <span style="width:6px;height:6px;border-radius:999px;background:#fff;display:inline-block;"></span>
    DEINE NÄCHSTE TOUR · SCHWEIZ
  </div>
  <h1 style="margin:0;font-size:52px;font-weight:700;line-height:1.05;letter-spacing:-1px;color:#fff;">
    Deine Velotour.<br/>
    <span style="font-style:italic;font-weight:500;">Perfekt geplant.</span>
  </h1>
  <p style="margin-top:20px;font-size:17px;line-height:1.55;color:rgba(255,255,255,0.90);max-width:480px;font-weight:400;">
    Wir kombinieren ÖV-Verbindung, Wetterprognose zur Ankunft und passende Routen
    zu einem persönlichen Score — für jede Disziplin.
  </p>
  <div style="display:flex;gap:10px;margin-top:28px;">
    {"".join(f'<span style="padding:6px 14px;border-radius:999px;background:rgba(255,255,255,0.14);color:#fff;font-size:13px;font-weight:600;border:1px solid rgba(255,255,255,0.28);">{l}</span>' for l in ["Rennrad","Gravel","MTB"])}
  </div>
  <div style="display:flex;gap:32px;margin-top:56px;color:rgba(255,255,255,0.92);">
    {"".join(f'<div><div style="font-size:32px;font-weight:700;letter-spacing:-0.5px;">{n}</div><div style="font-size:12px;color:rgba(255,255,255,0.75);font-weight:500;letter-spacing:0.3px;text-transform:uppercase;">{l}</div></div>' for n,l in [("248","Routen kuratiert"),("26","Kantone abgedeckt"),("5 min","SBB-Cache")])}
  </div>
</div>""", unsafe_allow_html=True)

    with col_right:
        with st.container():
            st.markdown("""<div style="background:#fff;border-radius:16px;padding:28px;
box-shadow:0 24px 60px rgba(44,44,42,0.25);border:1px solid rgba(255,255,255,0.6);margin-top:60px;margin-right:32px;">
<div style="margin-bottom:16px;">
  <div style="font-size:11.5px;color:var(--forest);font-weight:600;letter-spacing:0.5px;text-transform:uppercase;">Tourenplaner</div>
  <h2 style="margin:4px 0 0;font-size:22px;font-weight:700;color:var(--stone-900);letter-spacing:-0.3px;">Wohin heute?</h2>
</div>""", unsafe_allow_html=True)
            updated_form = _plan_form(form, dense=True)
            submitted = st.button("Destinationen finden →", key="hero_submit",
                                  use_container_width=True, type="primary")
            st.markdown("</div>", unsafe_allow_html=True)
    return updated_form, submitted


def render_hero_split(form: dict) -> tuple[dict, bool]:
    col_left, col_right = st.columns([1, 1], gap="large")
    with col_left:
        st.markdown("""<div style="background:#fff;border-radius:18px;padding:44px;
border:1px solid var(--stone-200);box-shadow:var(--shadow-card);">
<div style="display:inline-flex;align-items:center;gap:8px;padding:5px 12px;border-radius:999px;
background:var(--forest-pale);color:var(--forest-dark);font-size:11.5px;font-weight:600;
letter-spacing:0.4px;border:1px solid var(--forest-light);">
  <span style="width:6px;height:6px;border-radius:999px;background:var(--forest);display:inline-block;"></span>
  HEUTE · 12. APRIL · BERN
</div>
<h1 style="margin:20px 0 0;font-size:52px;font-weight:700;line-height:1.05;letter-spacing:-1px;color:var(--stone-900);">
  Deine Velotour.<br/>
  <span style="color:var(--forest);font-style:italic;font-weight:600;">Perfekt geplant.</span>
</h1>
<p style="margin-top:16px;font-size:16px;line-height:1.55;color:var(--stone-600);max-width:440px;">
  ÖV, Wetter und Route — kombiniert zu einem Score, der zu dir und deinem Tag passt.
</p>""", unsafe_allow_html=True)
        updated_form = _plan_form(form, dense=True)
        submitted = st.button("Destinationen finden →", key="split_submit",
                              use_container_width=True, type="primary")
        st.markdown("</div>", unsafe_allow_html=True)

    with col_right:
        st.markdown(f"""<div style="position:relative;border-radius:18px;overflow:hidden;
background-image:url({HERO_IMG});background-size:cover;background-position:center;min-height:580px;">
  <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(46,99,55,0.10) 0%,rgba(46,99,55,0.55) 100%);"></div>
  <div style="position:absolute;left:28px;right:28px;bottom:28px;color:#fff;font-family:var(--font);">
    <div style="font-size:11.5px;font-weight:600;letter-spacing:0.5px;text-transform:uppercase;opacity:0.85;">Heute aktiv</div>
    <div style="margin-top:6px;font-size:24px;font-weight:700;letter-spacing:-0.3px;">Lavaux · Genfersee</div>
    <div style="margin-top:14px;display:flex;gap:10px;flex-wrap:wrap;">
      <span class="vr-overlay-chip">☀️ 22°</span>
      <span class="vr-overlay-chip">🚆 48 min</span>
      <span class="vr-overlay-chip">🚴 38 km · Rennrad</span>
      <span style="display:inline-flex;align-items:center;gap:6px;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,0.95);color:var(--forest-dark);font-size:12.5px;font-weight:600;border:1px solid rgba(255,255,255,0.28);">Score 92</span>
    </div>
  </div>
</div>""", unsafe_allow_html=True)
    return updated_form, submitted


def render_trending(destinations: list[Destination], on_pick) -> None:
    st.markdown("""<div style="padding:48px 32px 32px;max-width:1280px;margin:0 auto;">
<div style="display:flex;align-items:baseline;justify-content:space-between;margin-bottom:22px;">
  <div>
    <div style="font-size:12px;color:var(--forest);font-weight:600;letter-spacing:0.5px;text-transform:uppercase;">Diese Woche beliebt</div>
    <h2 style="margin:4px 0 0;font-size:26px;font-weight:700;color:var(--stone-900);letter-spacing:-0.4px;">Trending Destinationen</h2>
  </div>
</div>""", unsafe_allow_html=True)

    cols = st.columns(4)
    for i, d in enumerate(destinations[:4]):
        with cols[i]:
            st.markdown(trend_card_html(d), unsafe_allow_html=True)
            if st.button(f"Öffnen", key=f"trend_{d.id}", use_container_width=True):
                on_pick(d)
    st.markdown("</div>", unsafe_allow_html=True)


def render_home(form: dict, hero_variant: str, on_submit, on_pick) -> dict:
    st.markdown('<div style="background:var(--stone);min-height:100vh;">', unsafe_allow_html=True)

    if hero_variant == "split":
        updated_form, submitted = render_hero_split(form)
    else:
        updated_form, submitted = render_hero_overlay(form)

    if submitted:
        on_submit()

    render_trending(DESTINATIONS, on_pick)
    st.markdown("</div>", unsafe_allow_html=True)
    return updated_form
