#!/usr/bin/env bash
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python3}"
VENV_DIR="${VENV_DIR:-.venv}"

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
  echo "❌ Python not found: $PYTHON_BIN"
  exit 1
fi

echo "➡️ Creating virtual environment in $VENV_DIR"
"$PYTHON_BIN" -m venv "$VENV_DIR"

# shellcheck disable=SC1091
source "$VENV_DIR/bin/activate"

echo "➡️ Upgrading pip"
python -m pip install --upgrade pip

echo "➡️ Installing project dependencies"
pip install -r requirements.txt

echo "✅ Environment ready."
echo "Next:"
echo "  source $VENV_DIR/bin/activate"
echo "  streamlit run app.py"
