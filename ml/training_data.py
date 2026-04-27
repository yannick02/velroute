"""Synthetic training data generator for VeloRoute recommender.

Since we have no real click-through data yet, we simulate plausible
user behaviour:
  - A user who chose a destination signals a positive label (score ~high)
  - The strength of the signal depends on how well the destination fits
    the user's stated preferences

The generated scores are noisy on purpose — ML should learn the
underlying pattern, not perfectly memorise the rule.
"""
from __future__ import annotations
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from data import DESTINATIONS
from ml.features import UserContext, extract_features, LEVEL_DIFFICULTY_FIT, _parse_travel_minutes

RNG = np.random.default_rng(42)

DISCIPLINES = ["road", "gravel", "mtb"]
LEVELS      = ["anfaenger", "mittel", "profi"]
MAX_TRAVELS = [45, 60, 90, 120, 150, 180, 240, 300]


def _oracle_score(dest, ctx: UserContext) -> float:
    """Rule-based score [0-100] used to label synthetic samples."""
    # Component weights (same as design brief)
    w_weather  = 0.35
    w_route    = 0.30
    w_travel   = 0.20
    w_pop      = 0.15

    base = (
        dest.breakdown.weather    * w_weather
        + dest.breakdown.route    * w_route
        + dest.breakdown.travel   * w_travel
        + dest.breakdown.popularity * w_pop
    )

    # Personalisation multipliers
    disc_boost = 1.10 if dest.discipline == ctx.discipline else 0.85
    level_fit  = LEVEL_DIFFICULTY_FIT.get((ctx.level, dest.difficulty), 0.5)
    level_boost = 0.80 + 0.40 * level_fit   # 0.80 … 1.20

    travel_min = _parse_travel_minutes(dest.sbb.duration)
    travel_ok  = travel_min <= ctx.max_travel
    travel_penalty = 1.0 if travel_ok else max(0.4, 1.0 - (travel_min - ctx.max_travel) / 120)

    score = base * disc_boost * level_boost * travel_penalty
    return float(np.clip(score, 0, 100))


def generate(n_users: int = 600) -> tuple[np.ndarray, np.ndarray]:
    """Return (X, y) where X is (N, F) float32 and y is (N,) float32."""
    X_rows, y_rows = [], []

    for _ in range(n_users):
        ctx = UserContext(
            discipline=RNG.choice(DISCIPLINES),
            level=RNG.choice(LEVELS),
            max_travel=int(RNG.choice(MAX_TRAVELS)),
        )
        for dest in DESTINATIONS:
            score = _oracle_score(dest, ctx)
            # Add realistic noise: ±8 points
            noise = RNG.normal(0, 8)
            y_val = float(np.clip(score + noise, 0, 100))

            X_rows.append(extract_features(dest, ctx))
            y_rows.append(y_val)

    return np.stack(X_rows), np.array(y_rows, dtype=np.float32)


if __name__ == "__main__":
    X, y = generate()
    print(f"Dataset: {X.shape[0]} samples, {X.shape[1]} features")
    print(f"Score range: {y.min():.1f} – {y.max():.1f}  mean={y.mean():.1f}")
