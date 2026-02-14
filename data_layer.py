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
    "latency_ms",
    "prompt_tokens",
    "completion_tokens",
    "total_tokens",
    "provider",
    "last_error",
    "ai_answer",
]

EDITABLE_COLUMNS = ["model", "temperature", "context_window", "system_prompt", "user_prompt", "tools"]
READONLY_COLUMNS = ["index", "ai_answer", "latency_ms", "prompt_tokens", "completion_tokens", "total_tokens", "provider", "last_error"]


def get_editable_columns(df: pd.DataFrame) -> List[str]:
    """Get list of editable columns, including any custom columns added."""
    custom_cols = [col for col in df.columns if col not in DEFAULT_COLUMNS and col not in READONLY_COLUMNS]
    return EDITABLE_COLUMNS + custom_cols





def add_row(df: pd.DataFrame) -> pd.DataFrame:
    """Add a new empty row to the dataframe."""
    new_row = {col: "" for col in df.columns}
    if "index" in df.columns:
        new_row["index"] = f"llm_{len(df)+1:03d}"
    new_df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    return new_df


def remove_row(df: pd.DataFrame, row_idx: int) -> pd.DataFrame:
    """Remove a row from the dataframe and reset indices."""
    df = df.drop(row_idx).reset_index(drop=True)
    # Update the 'index' column to match the new row positions if it exists
    # Note: This resets IDs to 0, 1, 2... if called. Keeping as is per existing logic but careful.
    if "index" in df.columns:
        df["index"] = df.index.astype(str)
    return df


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

    # Preserve custom columns and re-order default ones first
    custom_cols = [col for col in df.columns if col not in DEFAULT_COLUMNS]
    df = df[DEFAULT_COLUMNS + custom_cols]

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

    # Ensure numeric types for new metrics
    for col in ["latency_ms", "prompt_tokens", "completion_tokens", "total_tokens"]:
        if col in df.columns:
            try:
                df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
            except Exception:
                df[col] = 0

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
