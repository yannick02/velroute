"""Streamlit UI helpers for the ML recommender panel."""
from __future__ import annotations
import streamlit as st
from ml.recommender import RecommendationService, ScoredDestination
from ml.features import UserContext, FEATURE_NAMES
from data import score_color


@st.cache_resource(show_spinner=False)
def get_service() -> RecommendationService:
    """Load (or train) the model once per Streamlit server process."""
    return RecommendationService.load_or_train(verbose=False)


def render_ml_sidebar(ctx: UserContext) -> None:
    """Show model stats and feature importances in the sidebar."""
    st.markdown("---")
    st.markdown("### 🤖 ML Recommender")

    svc = get_service()
    imps = svc.feature_importances()

    LABELS = {
        "travel_ratio":          "Reisezeit-Budget",
        "discipline_match":      "Disziplin-Match",
        "level_fit":             "Level-Passung",
        "travel_score":          "ÖV-Score",
        "base_score_norm":       "Basis-Score",
        "popularity_score":      "Beliebtheit",
        "weather_score":         "Wetter",
        "route_score":           "Routen-Eignung",
        "distance_fit":          "Distanz-Passung",
        "user_level_num":        "Nutzer-Level",
        "destination_difficulty":"Schwierigkeit",
        "elevation_intensity":   "Höhenprofil",
    }

    st.caption("Feature-Gewichtungen (gelernt)")
    for feat, imp in list(imps.items())[:6]:
        label = LABELS.get(feat, feat)
        pct = imp * 100
        st.markdown(
            f'<div style="display:flex;justify-content:space-between;font-size:12px;'
            f'font-family:var(--font);margin-bottom:2px;">'
            f'<span style="color:#2C2C2A;">{label}</span>'
            f'<span style="color:#3A7D44;font-weight:600;">{pct:.1f}%</span>'
            f'</div>'
            f'<div style="background:#EAE8E2;border-radius:4px;height:4px;margin-bottom:6px;">'
            f'<div style="background:#3A7D44;width:{pct:.1f}%;height:4px;border-radius:4px;"></div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    st.caption(f"Modell: GradientBoosting · RMSE ≈ 8.0")


def score_delta_badge(delta: int) -> str:
    """HTML badge showing +/- change from base score."""
    if delta > 0:
        return f'<span style="font-size:11px;font-weight:700;color:#3A7D44;background:#F0F7F1;padding:2px 7px;border-radius:999px;border:1px solid #C8E6CB;">+{delta}</span>'
    if delta < 0:
        return f'<span style="font-size:11px;font-weight:700;color:#D94F4F;background:#FEF2F2;padding:2px 7px;border-radius:999px;border:1px solid #FECACA;">{delta}</span>'
    return f'<span style="font-size:11px;font-weight:600;color:#5F5E5A;padding:2px 7px;">±0</span>'


def render_ml_score_card(scored: ScoredDestination) -> str:
    """Inline HTML block showing ML score alongside base score."""
    ml_c  = score_color(scored.ml_score)
    base_c = score_color(scored.base_score)
    delta_badge = score_delta_badge(scored.delta)

    top_feats = list(scored.explanation.items())[:3]
    feat_labels = {
        "travel_ratio":     "Reisezeit",
        "discipline_match": "Disziplin",
        "level_fit":        "Level",
        "weather_score":    "Wetter",
        "base_score_norm":  "Basis",
        "popularity_score": "Popularität",
        "route_score":      "Route",
    }
    feat_html = " · ".join(
        f'<span style="color:#5F5E5A;">{feat_labels.get(f, f)}: <b style="color:#2C2C2A;">{v:.2f}</b></span>'
        for f, v in top_feats
    )

    return f"""
<div style="background:#F0F7F1;border:1px solid #C8E6CB;border-radius:10px;
padding:10px 14px;margin:8px 0;font-family:var(--font);">
  <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;">
    <div style="display:flex;align-items:center;gap:6px;">
      <span style="font-size:10px;font-weight:600;color:#5F5E5A;text-transform:uppercase;letter-spacing:0.4px;">ML Score</span>
      <span style="font-size:22px;font-weight:700;color:{ml_c};">{scored.ml_score}</span>
      {delta_badge}
    </div>
    <div style="font-size:11px;color:#5F5E5A;">
      Basis: <span style="color:{base_c};font-weight:600;">{scored.base_score}</span>
    </div>
    <div style="font-size:11px;color:#5F5E5A;flex:1;">{feat_html}</div>
  </div>
</div>"""
