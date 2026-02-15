# LLM-Chat-DEBUG

אפליקציית Streamlit לעריכה וניהול של `data.csv`, הרצת Generate דרך Webhook ל־n8n, ושמירת לוגים ב־`logs.csv`.

## מה קיים כרגע בפרויקט

- טעינת CSV והשלמת סכמה אוטומטית.
- עריכה מבוקרת של שורות מתוך UI.
- ולידציה לפני שמירה (`index`, `temperature`, `context_window`).
- Generate לשורה בודדת ולכל השורות.
- כתיבת לוגים לפעולות משמעותיות.
- שמירת מדדי ריצה (`latency_ms`, `tokens`, `provider`, `last_error`).

## מבנה קבצים

- `app.py` — ממשק Streamlit הראשי.
- `data_layer.py` — סכימה, טעינה/שמירה, ולידציה, פעולות שורות.
- `ai_sync.py` — אינטגרציית Webhook + ניהול תגובה + לוגים.
- `START_HERE_PYTHON.md` — דרישות סביבת עבודה והקמה.
- `ROADMAP_CHECKLIST.md` — צ'קליסט מצב עדכני.
- `PROJECT_GLOSSARY_HE.md` — מילון מושגים מעודכן.

## Setup מהיר

אפשרות 1 — ידנית:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

אפשרות 2 — עם סקריפט:

```bash
bash setup_env.sh
source .venv/bin/activate
streamlit run app.py
```

## קונפיגורציית Webhook

כיום `N8N_WEBHOOK_URL` מוגדר בקוד בתוך `ai_sync.py`.
מומלץ להעביר אותו למשתנה סביבה לפני שימוש מחוץ לפיתוח מקומי.

## מסמכים מומלצים לקריאה

1. `START_HERE_PYTHON.md`
2. `ROADMAP_CHECKLIST.md`
3. `PROJECT_GLOSSARY_HE.md`
