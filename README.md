# LLM-Chat-DEBUG

אפליקציית Streamlit לעריכת קובץ CSV של פרומפטים/פרמטרים ל‑LLM, הרצת Generate דרך Webhook (n8n), ושמירת לוגים.

## מה האפליקציה עושה

- טעינת `data.csv` והצגה בטבלה.
- עריכה מבוקרת של השדות המותרים.
- ולידציה לפני שמירה (`index`, `temperature`, `context_window`).
- יצירת תשובת AI לשורה בודדת או לכל השורות.
- שמירת היסטוריית קריאות ל‑`logs.csv`.

## מבנה קבצים

- `app.py` — ממשק Streamlit הראשי.
- `data_layer.py` — טעינה, סכימה, ולידציה, שמירה, פעולות שורות.
- `ai_sync.py` — קריאה ל‑Webhook + ניהול תגובה + לוגים.
- `data.csv` — מקור הנתונים.
- `logs.csv` — לוג קריאות Generate/Save.
- `requirements.txt` — תלויות Python.

## התקנה מהירה

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## הגדרת Webhook

כתובת ה‑Webhook מוגדרת בקובץ `ai_sync.py` דרך הקבוע:

```python
N8N_WEBHOOK_URL = "..."
```

אם רוצים להעביר את הפרויקט לגיטהאב (ולשתף קישור), מומלץ להוציא מפתחות/כתובות רגישות למשתני סביבה.

## זרימת עבודה מומלצת

1. לעדכן/להעלות `data.csv`.
2. לבצע Edit על שורות רלוונטיות.
3. ללחוץ `Validate Data`.
4. להפעיל `Generate` או `Generate ALL`.
5. לשמור עם `Save CSV`.

## הערות

- האפליקציה מיועדת לדיבוג ו-MVP, לא לפרודקשן.
- מומלץ להוסיף `.gitignore` ולוודא שקבצי סביבה (`.venv`, secrets) לא נכנסים לריפו.
