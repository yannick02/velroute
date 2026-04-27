"""Feature extraction for VeloRoute ML recommender.

Each (destination, user_context) pair is converted to a numeric
feature vector that the model can learn from.
"""
from __future__ import annotations
import numpy as np
from dataclasses import dataclass
from typing import Literal

DisciplineId = Literal["road", "gravel", "mtb"]
LevelId      = Literal["anfaenger", "mittel", "profi"]

LEVEL_KM_RANGE = {
    "anfaenger": (0,  30),
    "mittel":    (30, 60),
    "profi":     (60, 200),
}
LEVEL_NUM = {"anfaenger": 0, "mittel": 1, "profi": 2}
DIFFICULTY_NUM = {"Einfach": 0, "Mittel": 1, "Anspruchsvoll": 2}
LEVEL_DIFFICULTY_FIT = {
    # (user_level, destination_difficulty) -> fit score 0-1
    ("anfaenger", "Einfach"):      1.0,
    ("anfaenger", "Mittel"):       0.5,
    ("anfaenger", "Anspruchsvoll"):0.1,
    ("mittel",    "Einfach"):      0.7,
    ("mittel",    "Mittel"):       1.0,
    ("mittel",    "Anspruchsvoll"):0.7,
    ("profi",     "Einfach"):      0.4,
    ("profi",     "Mittel"):       0.8,
    ("profi",     "Anspruchsvoll"):1.0,
}


@dataclass
class UserContext:
    discipline: DisciplineId   = "road"
    level:      LevelId        = "mittel"
    max_travel: int            = 120        # minutes


FEATURE_NAMES = [
    "weather_score",
    "route_score",
    "travel_score",
    "popularity_score",
    "discipline_match",
    "level_fit",
    "distance_fit",
    "travel_ratio",          # actual_minutes / max_travel (capped 0-1)
    "elevation_intensity",   # m / km  (terrain hardness)
    "user_level_num",        # 0/1/2
    "destination_difficulty",# 0/1/2
    "base_score_norm",       # original score / 100
]


def _distance_fit(distance_km: int, level: LevelId) -> float:
    lo, hi = LEVEL_KM_RANGE[level]
    if distance_km < lo:
        return max(0.0, 1.0 - (lo - distance_km) / max(lo, 1))
    if distance_km > hi:
        return max(0.0, 1.0 - (distance_km - hi) / hi)
    return 1.0


def _parse_travel_minutes(duration: str) -> int:
    s = duration.strip()
    if "h" in s:
        parts = s.replace("min", "").split("h")
        return int(parts[0].strip()) * 60 + (int(parts[1].strip()) if parts[1].strip() else 0)
    if "min" in s:
        return int(s.replace("min", "").strip())
    return 180


def extract_features(dest, ctx: UserContext) -> np.ndarray:
    """Return a 1-D float32 feature vector for one (destination, context) pair."""
    travel_min = _parse_travel_minutes(dest.sbb.duration)
    elev_intensity = dest.elevation_m / max(dest.distance_km, 1)

    vec = [
        dest.breakdown.weather    / 100.0,
        dest.breakdown.route      / 100.0,
        dest.breakdown.travel     / 100.0,
        dest.breakdown.popularity / 100.0,
        1.0 if dest.discipline == ctx.discipline else 0.0,
        LEVEL_DIFFICULTY_FIT.get((ctx.level, dest.difficulty), 0.5),
        _distance_fit(dest.distance_km, ctx.level),
        min(travel_min / max(ctx.max_travel, 1), 1.5),   # >1 = over budget
        elev_intensity / 50.0,                            # normalise ~0-1
        LEVEL_NUM[ctx.level] / 2.0,
        DIFFICULTY_NUM.get(dest.difficulty, 1) / 2.0,
        dest.score / 100.0,
    ]
    return np.array(vec, dtype=np.float32)


def extract_feature_matrix(destinations: list, ctx: UserContext) -> np.ndarray:
    """Return (N, F) matrix for a list of destinations."""
    return np.stack([extract_features(d, ctx) for d in destinations])
