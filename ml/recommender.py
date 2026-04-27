"""High-level RecommendationService for VeloRoute.

Usage (in Streamlit):
    from ml.recommender import RecommendationService

    svc = RecommendationService.load_or_train()
    ranked = svc.rank(destinations, user_context)
    # ranked is a list of (Destination, ml_score) sorted best-first
"""
from __future__ import annotations
import numpy as np
from dataclasses import dataclass, replace
from pathlib import Path
from sklearn.pipeline import Pipeline

from ml.features import UserContext, extract_feature_matrix, FEATURE_NAMES
from ml.model import MODEL_PATH, load, train_and_save


@dataclass
class ScoredDestination:
    destination: object          # Destination dataclass
    ml_score: int                # 0-100 personalised score
    base_score: int              # original hardcoded score
    delta: int                   # ml_score - base_score
    explanation: dict[str, float]# top feature contributions


class RecommendationService:
    def __init__(self, pipeline: Pipeline):
        self._pipeline = pipeline

    # ── Factory ───────────────────────────────────────────────────
    @classmethod
    def load_or_train(cls, verbose: bool = False) -> "RecommendationService":
        """Load saved model if it exists, otherwise train from scratch."""
        if MODEL_PATH.exists():
            try:
                pipe = load()
                return cls(pipe)
            except Exception:
                pass
        if verbose:
            print("No saved model found — training now…")
        pipe = train_and_save(verbose=verbose)
        return cls(pipe)

    @classmethod
    def retrain(cls, verbose: bool = True) -> "RecommendationService":
        """Force re-training (e.g. after new data arrives)."""
        pipe = train_and_save(verbose=verbose)
        return cls(pipe)

    # ── Scoring ───────────────────────────────────────────────────
    def score(self, destinations: list, ctx: UserContext) -> np.ndarray:
        """Return raw float scores (0-100) for each destination."""
        X = extract_feature_matrix(destinations, ctx)
        raw = self._pipeline.predict(X)
        return np.clip(raw, 0, 100)

    def rank(self, destinations: list, ctx: UserContext) -> list[ScoredDestination]:
        """Return ScoredDestination list, best first."""
        scores = self.score(destinations, ctx)
        results = []
        for dest, ml_raw in zip(destinations, scores):
            ml_score  = int(round(ml_raw))
            base_score = dest.score
            delta     = ml_score - base_score

            # Simple per-feature contribution (weight × feature value)
            from ml.features import extract_features
            feat_vec = extract_features(dest, ctx)
            model = self._pipeline.named_steps["model"]
            if hasattr(model, "feature_importances_"):
                contribs = {
                    name: float(imp * val)
                    for name, imp, val in zip(
                        FEATURE_NAMES,
                        model.feature_importances_,
                        feat_vec,
                    )
                }
                # Keep top-5 by absolute contribution
                explanation = dict(
                    sorted(contribs.items(), key=lambda x: -abs(x[1]))[:5]
                )
            else:
                explanation = {}

            results.append(ScoredDestination(
                destination=dest,
                ml_score=ml_score,
                base_score=base_score,
                delta=delta,
                explanation=explanation,
            ))

        results.sort(key=lambda r: r.ml_score, reverse=True)
        return results

    # ── Introspection ─────────────────────────────────────────────
    def feature_importances(self) -> dict[str, float]:
        from ml.model import feature_importances
        return feature_importances(self._pipeline, FEATURE_NAMES)
