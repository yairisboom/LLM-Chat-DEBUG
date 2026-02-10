"""Simple data layer helpers for the CSV editor.

Provides basic load/save/validation/schema helpers used by the Streamlit app.
"""
import pandas as pd
from typing import List

DEFAULT_COLUMNS = [
    "index",
    "model",
    "temperature",
    "context_window",
    "system_prompt",
    "user_prompt",
    "tools",
    "ai_answer",
]

EDITABLE_COLUMNS = ["model", "temperature", "context_window", "system_prompt", "user_prompt", "tools"]
READONLY_COLUMNS = ["index", "ai_answer"]


def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df


def save_csv(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False)


def ensure_schema(df: pd.DataFrame) -> pd.DataFrame:
    # Ensure all default columns exist, append missing ones with empty values
    for col in DEFAULT_COLUMNS:
        if col not in df.columns:
            df[col] = ""

    # re-order columns to default order
    df = df[DEFAULT_COLUMNS]

    # Try to coerce types for some columns
    if "temperature" in df.columns:
        try:
            df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce").fillna(0.0)
        except Exception:
            df["temperature"] = 0.0

    if "context_window" in df.columns:
        try:
            df["context_window"] = pd.to_numeric(df["context_window"], errors="coerce").fillna(0).astype(int)
        except Exception:
            df["context_window"] = 0

    return df


def validate(df: pd.DataFrame) -> List[str]:
    errors: List[str] = []

    # Basic checks
    if df.empty:
        return ["Dataframe is empty"]

    # required columns
    for col in ["index", "model"]:
        if col not in df.columns:
            errors.append(f"Missing required column: {col}")

    # index uniqueness
    if "index" in df.columns:
        if df["index"].isnull().any() or (df["index"] == "").any():
            errors.append("Some rows have empty 'index' values")
        if df["index"].duplicated().any():
            errors.append("Duplicate 'index' values found")

    # temperature range
    if "temperature" in df.columns:
        temps = pd.to_numeric(df["temperature"], errors="coerce")
        if temps.isnull().any():
            errors.append("Some 'temperature' values are not numeric")
        else:
            if not temps.between(0.0, 2.0).all():
                errors.append("'temperature' must be between 0.0 and 2.0")

    # context_window positive int
    if "context_window" in df.columns:
        try:
            cw = pd.to_numeric(df["context_window"], errors="coerce").fillna(0).astype(int)
            if (cw < 0).any():
                errors.append("'context_window' must be non-negative")
        except Exception:
            errors.append("Invalid 'context_window' values")

    return errors
