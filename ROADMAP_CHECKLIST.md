# MVP Checklist — CSV Table Editor + AI Sync Stub

מסמך זה מתרגם את מפת הדרך שלך למשימות קטנות בסגנון GitHub Checklist, כדי שתוכל להתקדם שלב-שלב ולסמן ✅.

## Epic 0 — Project Goal

- [ ] להגדיר את מטרת ה-MVP במסמך הפרויקט: טעינת CSV, עריכה מבוקרת, שמירה ל-CSV, וסנכרון AI בסטאב.
- [ ] להגדיר מה *לא* נכנס ל-MVP (אימותים מתקדמים, הרשאות משתמשים, אינטגרציית LLM אמיתית).

---

## Epic 1 — Data Schema

### Task 1.1 — Columns definition
- [ ] להגדיר רשימת עמודות קבועה:
  - [ ] `index`
  - [ ] `model`
  - [ ] `temperature`
  - [ ] `context_window`
  - [ ] `system_prompt`
  - [ ] `user_prompt`
  - [ ] `tools`
  - [ ] `ai_answer`

### Task 1.2 — Editability rules
- [ ] להגדיר Editable:
  - [ ] `temperature`
  - [ ] `context_window`
  - [ ] `system_prompt`
  - [ ] `user_prompt`
  - [ ] `tools`
- [ ] להגדיר Read-only:
  - [ ] `index`
  - [ ] `model`
  - [ ] `ai_answer`

### Task 1.3 — Uniqueness rule
- [ ] להגדיר כלל: `index` חייב להיות ייחודי (ללא כפילויות).

**Definition of Done (Epic 1):**
- [ ] הסכמה קבועה ומתועדת.
- [ ] חוקי עריכה/קריאה בלבד מוגדרים וברורים.

---

## Epic 2 — Data Layer (CSV ↔ Table in memory)

### Task 2.1 — Load
- [ ] לממש קריאה של `data.csv` לטבלה בזיכרון.
- [ ] לטפל במקרה שקובץ לא קיים/ריק עם הודעה ברורה.

### Task 2.2 — Ensure Schema
- [ ] לוודא שכל העמודות קיימות.
- [ ] אם חסרה עמודה (למשל `ai_answer`) — להוסיף אותה עם ערכים ריקים.
- [ ] לסדר את סדר העמודות לפי הסכמה הרשמית.

### Task 2.3 — Validate + Duplicate Check
- [ ] כלל: `temperature` מספר בטווח `[0, 2]`.
- [ ] כלל: `context_window` מספר חיובי.
- [ ] כלל: אין `index` כפול.
- [ ] לאסוף את כל השגיאות לרשימה במקום לעצור בשגיאה הראשונה.

### Task 2.4 — Save
- [ ] לממש שמירה של כל הטבלה חזרה ל-`data.csv`.
- [ ] להבטיח שהשדות נשמרים לפי סדר העמודות שהוגדר.

**Definition of Done (Epic 2):**
- [ ] אפשר לטעון, לאמת, ולשמור נתונים באופן יציב.
- [ ] מקרי שגיאה נפוצים מדווחים למשתמש.

---

## Epic 3 — UI Layer (single screen)

### Task 3.1 — Table rendering
- [ ] להציג את כל השורות והעמודות בטבלה אחת.

### Task 3.2 — Locked columns
- [ ] לנעול עריכה בעמודות: `index`, `model`, `ai_answer`.
- [ ] לאפשר עריכה רק בעמודות ה-Editable.

### Task 3.3 — Add row (optional)
- [ ] להוסיף אפשרות יצירת שורה חדשה.
- [ ] לקבוע איך נקבע `index` חדש (למשל אוטומטית).

### Task 3.4 — Save button
- [ ] להוסיף כפתור Save שמפעיל Validate לפני כתיבה.
- [ ] אם יש שגיאות — למנוע שמירה ולהציג פירוט.

### Task 3.5 — Validation feedback
- [ ] להציג שגיאות ברורות למשתמש (למשל טמפ’ לא תקינה/דופליקטים).

**Definition of Done (Epic 3):**
- [ ] המשתמש יכול לערוך רק מה שמותר, לקבל פידבק, ולשמור.

---

## Epic 4 — AI Sync (Stub only)

### Task 4.1 — Row selection
- [ ] לאפשר בחירת שורה לפי `index` (או בחירה מתוך הטבלה).

### Task 4.2 — Generate action
- [ ] להוסיף כפתור `Generate`.

### Task 4.3 — Stub response
- [ ] לממש `call_llm_stub()` שמחזיר טקסט דמה בפורמט עקבי, למשל:
  - [ ] `model=...`
  - [ ] `temp=...`
  - [ ] `prompt=...`

### Task 4.4 — Write-back
- [ ] לעדכן את `ai_answer` בשורה שנבחרה.
- [ ] להחליט אם לשמור מיד אוטומטית או דרך Save ידני.

**Definition of Done (Epic 4):**
- [ ] זרימה מלאה עובדת: בחירה → Generate → תשובה → כתיבה לטבלה.

---

## Epic 5 — Logs (impressive mini-upgrade)

### Task 5.1 — Log schema
- [ ] ליצור `logs.csv` עם עמודות:
  - [ ] `timestamp`
  - [ ] `model`
  - [ ] `temperature`
  - [ ] `context_window`
  - [ ] `system_prompt`
  - [ ] `user_prompt`
  - [ ] `tools`
  - [ ] `ai_answer`

### Task 5.2 — Log on generate/save
- [ ] בכל `Generate` להוסיף שורת לוג.
- [ ] (אופציונלי) בכל Save להוסיף שורת לוג נפרדת.

**Definition of Done (Epic 5):**
- [ ] לכל פעולה משמעותית יש עקבות ב-`logs.csv`.

---

## Epic 6 — “Likely change requests” readiness

- [ ] שינוי סכמה (למשל הוספת `score`) ניתן לביצוע ע"י עדכון מקור סכמה יחיד.
- [ ] שינוי חוק כפילויות (למשל לפי `model + system_prompt`) ניתן לביצוע במקום אחד בשכבת הולידציה.
- [ ] הוספת חוק ולידציה חדש אינה שוברת את הזרימה הקיימת.
- [ ] מעבר מ-Stub ל-LLM אמיתי דורש החלפת מודול קריאה יחיד.

**Definition of Done (Epic 6):**
- [ ] ארכיטקטורה מודולרית שמאפשרת שינויים מהירים.

---

## Suggested Milestones

- [ ] **Milestone A:** Epics 1–2 (Data-first)
- [ ] **Milestone B:** Epic 3 (UI usable)
- [ ] **Milestone C:** Epic 4 (AI stub flow)
- [ ] **Milestone D:** Epic 5–6 (logs + extensibility)

---

## Final MVP Acceptance Criteria

- [ ] האפליקציה טוענת `data.csv` ומציגה טבלה מלאה.
- [ ] ניתן לערוך רק עמודות שהוגדרו Editable.
- [ ] ולידציה חוסמת שמירה לא תקינה (כולל כפילויות `index`).
- [ ] Save כותב חזרה ל-CSV בפורמט ובסדר עמודות נכון.
- [ ] Generate ממלא `ai_answer` דרך Stub.
- [ ] קיימים לוגים ב-`logs.csv` לפעולות נבחרות.
