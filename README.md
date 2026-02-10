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

## איפה רואים את ה-Roadmap?

ה-Roadmap שלך נמצא בקובץ:

- `ROADMAP_CHECKLIST.md`

זה הקובץ הראשי שממנו עובדים. הוא מחולק ל-Epics ו-Tasks עם checkbox.

## איך לדעת מה לכתוב עכשיו (בדיוק)

תעבוד לפי הסדר הבא:

1. פתח `ROADMAP_CHECKLIST.md`.
2. קח רק את **Milestone A** (Epics 1–2).
3. כתוב רק את הקבצים הבאים בשלב ראשון:
   - `data_layer.py` (Load / Ensure Schema / Validate / Save)
4. רק אחרי שזה עובד — עבור ל-`app.py` (UI בסיסי).
5. בסוף הוסף `ai_sync.py` (Generate stub).

אם נתקעת — תשלח לי איזה Task אתה עושה כרגע (למשל: "Epic 2 / Task 2.3"),
ואני אגיד לך בדיוק מה לכתוב באותו רגע.

## מה יש כאן

- `setup_env.sh` — סקריפט אוטומטי ליצירת סביבת פיתוח
- `requirements.txt` — תלויות ראשוניות (`pandas`, `streamlit`)
- `app.py` — אפליקציית Streamlit מינימלית לבדיקת תקינות הסביבה
- `START_HERE_PYTHON.md` — מסמך התחלה למתחילים
- `ROADMAP_CHECKLIST.md` — תוכנית העבודה המלאה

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

## רוצה להבין את המושגים לפני כתיבת קוד?

פתח את הקובץ:

- `PROJECT_GLOSSARY_HE.md`

שם יש הסבר קצר וברור על: `index`, `model`, `temperature`, `context_window`, `system_prompt`, `user_prompt`, `tools`, `ai_answer`.
