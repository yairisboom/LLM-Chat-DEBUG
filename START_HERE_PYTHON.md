# START HERE (Python)

מסמך קצר להתחלה מהירה לפני העלאה ל-GitHub.

## 1) דרישות

- Python 3.10+
- pip

## 2) הרצה מקומית

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## 3) בדיקה בסיסית

- האפליקציה נפתחת בדפדפן.
- נטען `data.csv`.
- אפשר לערוך שורה ולשמור.
- נוצר/מתעדכן `logs.csv` אחרי Generate.

## 4) לפני שמעלים ל-GitHub

- לבדוק שאין secrets בקבצים.
- לוודא ש-`N8N_WEBHOOK_URL` תקין או מוחלף למשתנה סביבה.
- להוסיף `.gitignore` אם חסר.

## 5) פקודות Git מהירות

```bash
git add .
git commit -m "docs: refresh project README and quick start"
git push
```
