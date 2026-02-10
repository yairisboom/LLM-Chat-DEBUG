"""AI sync helpers: simple stub for LLM response and logging.

This provides a minimal `call_llm_stub` and `log_call` used by the Streamlit app.
"""
import csv
from typing import Dict, Any
from datetime import datetime


def call_llm_stub(row: Dict[str, Any]) -> str:
    # Simple deterministic stubbed response for development
    idx = row.get("index", "<no-id>")
    user_prompt = row.get("user_prompt", "")
    model = row.get("model", "model")
    return f"[STUB RESPONSE]\nTime Generated: {datetime.utcnow().isoformat()}\nModel: {model}\nTemperature: {row.get('temperature', '')}\nSystem Prompt: {row.get('system_prompt', '')}\nUser Prompt: {user_prompt}\n"


def log_call(row: Dict[str, Any], response: str, path: str = "logs.csv", action: str = "generate") -> None:
    # New header includes action and some metadata
    header = ["timestamp", "index", "action", "model", "temperature", "system_prompt", "user_prompt", "response"]
    row_idx = row.get("index", "")
    model = row.get("model", "")
    temperature = row.get("temperature", "")
    system_prompt = row.get("system_prompt", "")
    user_prompt = row.get("user_prompt", "")

    write_header = False
    try:
        with open(path, "r", newline="", encoding="utf-8") as f:
            # check if header present
            existing = f.readline()
            if not existing:
                write_header = True
    except FileNotFoundError:
        write_header = True

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(header)
        writer.writerow([
            datetime.utcnow().isoformat(),
            row_idx,
            action,
            model,
            temperature,
            system_prompt,
            user_prompt,
            response,
        ])
