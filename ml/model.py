"""Model training, evaluation and persistence for VeloRoute recommender.

Trains two models and keeps the better one (by RMSE on a hold-out set):
  1. Random Forest Regressor   — robust, interpretable feature importances
  2. Gradient Boosting         — usually slightly more accurate

The winner is saved as ml/model.pkl and loaded by the service at startup.
"""
from __future__ import annotations
import os
import pickle
import numpy as np
from pathlib import Path

from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

MODEL_PATH = Path(__file__).parent / "model.pkl"


def _rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.sqrt(mean_squared_error(y_true, y_pred)))


def train(X: np.ndarray, y: np.ndarray, verbose: bool = True) -> Pipeline:
    """Train both candidates, return the better pipeline (scaler + model)."""
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.20, random_state=42
    )

    candidates = {
        "RandomForest": RandomForestRegressor(
            n_estimators=200,
            max_depth=8,
            min_samples_leaf=4,
            random_state=42,
            n_jobs=-1,
        ),
        "GradientBoosting": GradientBoostingRegressor(
            n_estimators=200,
            max_depth=4,
            learning_rate=0.05,
            subsample=0.8,
            random_state=42,
        ),
    }

    best_name, best_pipe, best_rmse = None, None, float("inf")

    for name, estimator in candidates.items():
        pipe = Pipeline([
            ("scaler", StandardScaler()),
            ("model",  estimator),
        ])
        pipe.fit(X_train, y_train)
        val_pred = pipe.predict(X_val)
        rmse = _rmse(y_val, val_pred)
        if verbose:
            print(f"  {name:20s}  RMSE={rmse:.2f}")
        if rmse < best_rmse:
            best_rmse, best_name, best_pipe = rmse, name, pipe

    if verbose:
        print(f"\n  Winner: {best_name}  (RMSE {best_rmse:.2f})")

    return best_pipe


def save(pipeline: Pipeline, path: Path = MODEL_PATH) -> None:
    with open(path, "wb") as f:
        pickle.dump(pipeline, f)


def load(path: Path = MODEL_PATH) -> Pipeline:
    with open(path, "rb") as f:
        return pickle.load(f)


def feature_importances(pipeline: Pipeline, feature_names: list[str]) -> dict[str, float]:
    """Return sorted {feature: importance} from the underlying tree model."""
    model = pipeline.named_steps["model"]
    if hasattr(model, "feature_importances_"):
        imps = model.feature_importances_
        return dict(sorted(zip(feature_names, imps), key=lambda x: -x[1]))
    return {}


def train_and_save(verbose: bool = True) -> Pipeline:
    """Full pipeline: generate data → train → evaluate → save."""
    if verbose:
        print("Generating synthetic training data…")
    from ml.training_data import generate
    X, y = generate(n_users=800)
    if verbose:
        print(f"  {len(X)} samples, {X.shape[1]} features\n")
        print("Training models…")
    pipeline = train(X, y, verbose=verbose)
    save(pipeline)
    if verbose:
        print(f"\n  Model saved → {MODEL_PATH}")
    return pipeline


if __name__ == "__main__":
    from ml.features import FEATURE_NAMES
    pipe = train_and_save(verbose=True)
    print("\nFeature importances:")
    for feat, imp in feature_importances(pipe, FEATURE_NAMES).items():
        bar = "█" * int(imp * 40)
        print(f"  {feat:25s} {bar}  {imp:.3f}")
