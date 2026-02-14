# Data Roadmap Checklist (Current Status)

צ'קליסט מעודכן למצב הנוכחי של הפרויקט, כולל מה קיים ומה מומלץ להשלים בהמשך.

## Epic 1 — Data Schema

- [x] סכימת עמודות ברירת מחדל מוגדרת במקום מרכזי (`DEFAULT_COLUMNS`).
- [x] הפרדה בין עמודות Editable ו־Read-only.
- [x] אכיפת ייחודיות עבור `index` בזמן ולידציה.
- [ ] להוסיף תיעוד פורמלי לגרסאות סכמה (schema versioning).

## Epic 2 — Data Layer

- [x] טעינה של `data.csv` לזיכרון.
- [x] השלמת עמודות חסרות אוטומטית (`ensure_schema`).
- [x] ולידציה בסיסית (`index`, `temperature`, `context_window`).
- [x] שמירה חזרה ל־CSV.
- [ ] להוסיף בדיקות יחידה לולידציה (edge cases).

## Epic 3 — UI Layer (Streamlit)

- [x] הצגת טבלה מלאה למסך אחד.
- [x] עריכת שורה דרך טופס ייעודי.
- [x] הוספת/מחיקת שורות מתוך הממשק.
- [x] פעולת Validate לפני Save.
- [ ] להוסיף תצוגת שגיאות מרוכזת עם קישור לשורות בעייתיות.

## Epic 4 — AI Sync

- [x] אינטגרציית Webhook ל־n8n.
- [x] עדכון `ai_answer` לשורה בודדת.
- [x] איסוף מדדי latency / token usage לתוך הטבלה.
- [ ] הוספת מנגנון retry מובנה על שגיאות רשת.

## Epic 5 — Logging & Observability

- [x] כתיבה ל־`logs.csv` על פעולות Generate/Save.
- [x] שדות לוג מרכזיים: timestamp, model, prompts, response.
- [ ] להוסיף מזהה משתמש/סשן לכל שורת לוג לניתוח מתקדם.

## Epic 6 — Hardening לפני Production

- [ ] להעביר URL וטוקנים רגישים למשתני סביבה.
- [ ] להוסיף בדיקות אוטומטיות (lint + tests).
- [ ] להוסיף `.gitignore` מסודר ל־Python/Streamlit.
- [ ] להגדיר CI בסיסי להרצת בדיקות על כל PR.

---

## Milestones מומלצים

- [x] **A — Data foundations** (Schema + Data Layer)
- [x] **B — UI editable flow**
- [x] **C — AI generation integration**
- [ ] **D — Production readiness**
