# Setup Environment Requirements (Python)

מסמך מעודכן להקמה והרצה של הפרויקט **LLM-Chat-DEBUG**.

## דרישות מערכת

- Python `3.10` ומעלה.
- `pip` עדכני.
- מערכת macOS / Linux (ב-Windows מומלץ להריץ דרך WSL).

## התקנה מהירה

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## הרצה מקומית

```bash
source .venv/bin/activate
streamlit run app.py
```

## בדיקת תקינות בסיסית

1. האפליקציה נפתחת בדפדפן ללא שגיאה.
2. נטען הקובץ `data.csv`.
3. אפשר לערוך שורה ולבצע `Save CSV`.
4. פעולה של `Generate` מעדכנת את עמודת `ai_answer`.

## תלויות מרכזיות

- `streamlit` — ממשק משתמש.
- `pandas` — טעינה/שמירה/ולידציה של CSV.
- `requests` — קריאות Webhook ל־n8n.

## לפני העלאה ל־GitHub

- לוודא שאין Secrets בקוד (לדוגמה `N8N_WEBHOOK_URL` קשיח).
- להעדיף שימוש במשתני סביבה לקונפיגורציה רגישה.
- לוודא שקבצי סביבת פיתוח (`.venv`) לא נכללים ב־commit.
