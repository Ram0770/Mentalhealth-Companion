"""
Experimental ML model trained ONCE (not on every request) from mh.csv.

Honest evaluation: accuracy is measured with 5-fold cross-validation and
compared with a 'always predict the most common class' baseline. The old
app added +0.3 to the displayed accuracy; that has been removed.
"""
import os
import threading
import pandas as pd
from django.conf import settings
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

FEATURES = ["self_employed", "family_history", "treatment", "Growing_Stress", "Changes_Habits",
            "Mental_Health_History", "Mood_Swings", "Coping_Struggles", "Work_Interest",
            "Social_Weakness", "mental_health_interview"]
TARGET = "care_options"
_lock = threading.Lock()
_state = {}


def _make(model):
    return Pipeline([("prep", ColumnTransformer([("oh", OneHotEncoder(handle_unknown="ignore"), FEATURES)])),
                     ("clf", model)])


def _load():
    with _lock:
        if _state:
            return _state
        df = pd.read_csv(os.path.join(settings.BASE_DIR, "mh.csv"))
        X, y = df[FEATURES].fillna("No"), df[TARGET]
        cv = StratifiedKFold(5, shuffle=True, random_state=42)
        candidates = {
            "Random Forest": _make(RandomForestClassifier(n_estimators=200, random_state=42)),
            "Logistic Regression": _make(LogisticRegression(max_iter=1000)),
        }
        results = {n: float(cross_val_score(m, X, y, cv=cv).mean()) for n, m in candidates.items()}
        best = max(results, key=results.get)
        model = candidates[best].fit(X, y)
        _state.update(
            model=model, best=best, results=results,
            baseline=float(y.value_counts(normalize=True).max()),
            rows=len(df), unique_rows=int((~X.duplicated()).sum()),
            classes=y.value_counts().to_dict(),
        )
        return _state


def predict(answers):
    s = _load()
    row = pd.DataFrame([{k: answers[k] for k in FEATURES}])
    proba = s["model"].predict_proba(row)[0]
    classes = list(s["model"].classes_)
    top = max(range(len(classes)), key=lambda i: proba[i])
    return dict(label=classes[top], confidence=round(float(proba[top]) * 100),
                probs={c: round(float(p) * 100) for c, p in zip(classes, proba)})


def insights():
    s = _load()
    return {k: s[k] for k in ("best", "results", "baseline", "rows", "unique_rows", "classes")}
