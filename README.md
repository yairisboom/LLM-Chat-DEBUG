# LLM-Chat-DEBUG — Python Dev Environment

זה סטאפ בסיסי כדי להתחיל לפתח את ה-MVP בפייתון.

## איפה כותבים את הקוד?

הקוד נכתב **בקבצים של הפרויקט בתיקייה הזו** (`/workspace/LLM-Chat-DEBUG`).

הדרך המומלצת:

1. פותחים עורך קוד (למשל VS Code/PyCharm) על התיקייה של הפרויקט.
2. יוצרים/עורכים קבצים כמו:
   - `app.py`
   - `data_layer.py`
   - `ai_sync.py`
3. מריצים את הקוד מהטרמינל בתוך אותה תיקייה.

אפשר גם לכתוב לי כאן בצ׳אט מה ליצור, ואני אבנה עבורך את הקבצים ישירות בפרויקט.

## מה יש כאן

- `setup_env.sh` — סקריפט אוטומטי ליצירת סביבת פיתוח
- `requirements.txt` — תלויות ראשוניות (`pandas`, `streamlit`)
- `app.py` — אפליקציית Streamlit מינימלית לבדיקת תקינות הסביבה

## איך מתחילים

```bash
bash setup_env.sh
source .venv/bin/activate
streamlit run app.py
```

אם הכל תקין, יופיע מסך "Python environment is ready".

## שלב הבא מומלץ

ליצור את הקבצים:

- `data_layer.py`
- `ai_sync.py`

ואז לממש לפי הסדר:

1. Load CSV
2. Ensure schema
3. Validate
4. Save
5. UI editing + Generate stub
