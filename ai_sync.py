"""AI sync helpers: simple stub for LLM response and logging.

This provides a minimal `call_llm_stub` and `log_call` used by the Streamlit app.
"""
import csv
import json
import time
import requests
from typing import Dict, Any, Optional
from datetime import datetime
from zoneinfo import ZoneInfo

# --- CONFIGURATION ---
N8N_WEBHOOK_URL = "https://yairboom12.app.n8n.cloud/webhook/588b0bef-3dd9-4370-a01f-fbe123db0c1e"


def call_llm_stub(row: Dict[str, Any]) -> str:
    # Simple deterministic stubbed response for development
    idx = row.get("index", "<no-id>")
    user_prompt = row.get("user_prompt", "")
    model = row.get("model", "model")
    return f"""[STUB RESPONSE]
    Time Generated (Israel): {datetime.now(ZoneInfo("Asia/Jerusalem")).isoformat()}
    Model: {model}
    Temperature: {row.get('temperature', '')}
    System Prompt: {row.get('system_prompt', '')}
    User Prompt: {user_prompt}
    """


def call_n8n_webhook(row: Dict[str, Any], webhook_url: str, auth_token: Optional[str] = None, session_id: str = "default-session") -> Dict[str, Any]:
    """Call n8n webhook and return structured response with usage metrics."""
    # Prepare payload matching the API contract
    payload = {
        "index": row.get("index"),
        "model": row.get("model"),
        "temperature": row.get("temperature"),
        "context_window": row.get("context_window"),
        "system_prompt": row.get("system_prompt"),
        "user_prompt": row.get("user_prompt"),
        "tools": row.get("tools"),
        # n8n Chat Trigger / Memory often requires sessionId
        "sessionId": session_id,
        "meta": {
            "source": "streamlit-debug-app",
            "timestamp": datetime.now().isoformat()
        }
    }
    
    headers = {"Content-Type": "application/json"}
    if auth_token:
        headers["Authorization"] = f"Bearer {auth_token}"

    start_time = time.perf_counter()
    
    try:
        response = requests.post(webhook_url, json=payload, headers=headers, timeout=45)
        response.raise_for_status()
        result = response.json()
        
    except requests.exceptions.RequestException as e:
        end_time = time.perf_counter()
        return {
            "ai_answer": None,
            "latency_ms": int((end_time - start_time) * 1000),
            "error": str(e),
            "provider": "error",
            "usage": {}
        }
    except ValueError as e: # JSON decode error
        end_time = time.perf_counter()
        return {
            "ai_answer": None,
            "latency_ms": int((end_time - start_time) * 1000),
            "error": f"Invalid JSON response: {str(e)}",
            "provider": "error",
            "usage": {}
        }

    end_time = time.perf_counter()
    latency_ms = int((end_time - start_time) * 1000)

    # Parse standard response contract
    # Expecting: { "ai_answer": "...", "usage": { "prompt_tokens": 123, ... }, "provider": "openai", ... }
    
    usage = result.get("usage", {})
    
    return {
        "ai_answer": result.get("ai_answer"),
        "latency_ms": latency_ms,
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "total_tokens": usage.get("total_tokens"),
        "provider": result.get("provider", "n8n"),
        "last_error": (result["error"].get("message") if isinstance(result["error"], dict) else str(result["error"])) if "error" in result else None
    }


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
            datetime.now().isoformat(),
            row_idx,
            action,
            model,
            temperature,
            system_prompt,
            user_prompt,
            response,
        ])
