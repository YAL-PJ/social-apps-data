# Content Performance Dashboard

מערכת אישית לניהול וניתוח ביצועים של תוכן ברשתות חברתיות במקום אחד.

המטרה היא לחסוך כניסה ידנית לכל חשבון בנפרד — YouTube, Instagram, Facebook, TikTok, X ו-Threads — ולהציג בדשבורד אחד את ביצועי הפוסטים, הסרטונים והתובנות החשובות ליצירת תוכן.

---

## מה קיים כרגע

זהו MVP עובד שמתחיל פשוט ומוכן להתרחבות:

- דשבורד Streamlit מקומי.
- מסד נתונים SQLite מקומי.
- טופס הזנה ידנית לפוסטים וסרטונים.
- שמירת נתוני ביצועים בסיסיים ומתקדמים.
- מסך Basic Dashboard לסיכום מהיר.
- מסך Advanced Performance לניתוח לפי פלטפורמה, נושא, Hook וסוג תוכן.
- מסך Insights & Recommendations לתובנות פעולה ראשוניות.
- שלדי connectors עתידיים ל-APIs של הפלטפורמות.

---

## למה להתחיל בהזנה ידנית

חלק מה-APIs החברתיים דורשים אישורים, חשבונות Business/Creator או עלויות. לכן ה-MVP מתחיל מהזנה ידנית כדי לקבל ערך מיד:

- לראות כל פוסט וסרטון במקום אחד.
- להבין Top Posts.
- להשוות בין פלטפורמות.
- לזהות נושאים ו-Hooks שעובדים.
- להוסיף API אחד בכל פעם בלי לשנות את מבנה הדאטה.

---

## השוואת אפשרויות חינמיות

| אפשרות | מחיר | קושי | גמישות | הערות | התאמה |
|---|---:|---:|---:|---|---:|
| Google Sheets + Apps Script | חינם | נמוך | בינונית | טוב להתחלה מהירה, פחות נוח לדשבורד מתקדם | ⭐⭐⭐⭐⭐ |
| Looker Studio + Sheets | חינם | נמוך | גבוהה | דשבורדים יפים, תלוי באיכות הנתונים ב-Sheets | ⭐⭐⭐⭐⭐ |
| n8n Self Hosted | חינם | בינוני | גבוהה מאוד | מצוין לאוטומציות, דורש שרת/הרצה עצמית | ⭐⭐⭐⭐ |
| Python + Streamlit + SQLite | חינם | בינוני | גבוהה מאוד | הכי מתאים למערכת אישית עם ניתוחים ותובנות | ⭐⭐⭐⭐⭐ |
| Grafana + Database | חינם | גבוה | גבוהה מאוד | חזק מאוד, אבל כבד מדי להתחלה | ⭐⭐⭐ |
| Power BI | מוגבל | נמוך | גבוהה | לא תמיד חינמי כשצריך שיתוף/רענון מתקדם | ⭐⭐ |

הבחירה בפרויקט הזה: **Python + Streamlit + SQLite**.

---

## תמיכת פלטפורמות מתוכננת

| פלטפורמה | דרך חיבור | סטטוס MVP | הערות |
|---|---|---|---|
| YouTube | YouTube Data API / YouTube Analytics API | ידני כרגע, connector בהמשך | יעד ראשון לאוטומציה |
| Instagram | Meta Graph API | ידני כרגע, connector בהמשך | דורש Creator/Business |
| Facebook | Meta Graph API | ידני כרגע, connector בהמשך | מתאים ל-Page insights ו-post insights |
| TikTok | API / CSV / הזנה ידנית | ידני כרגע | תלוי בגישה ל-API |
| Threads | Threads API | ידני כרגע | אנליטיקה מלאה עשויה להיות מוגבלת |
| X | API / CSV / ידני | ידני כרגע | API עלול להיות בתשלום או מוגבל |

---

## טכנולוגיות

- Python
- Streamlit
- SQLite
- Pandas
- Plotly
- Requests
- python-dotenv
- Git + GitHub

---

## מבנה הפרויקט

```text
content-dashboard/
  app.py
  collectors/
    base.py
    youtube.py
    instagram.py
    facebook.py
    tiktok.py
    threads.py
    x.py
  data/
    dashboard.db          # נוצר מקומית ולא נכנס ל-Git
  pages/
    1_basic.py
    2_advanced.py
    3_insights.py
  utils/
    analytics.py
    config.py
    database.py
  tests/
    test_analytics.py
    test_database.py
  .env.example
  .gitignore
  requirements.txt
  README.md
```

---

## התקנה והרצה

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

המסד `data/dashboard.db` ייווצר אוטומטית בהרצה הראשונה.


---

## הפעלה מהירה — מה עושים בפועל

### 1. פותחים טרמינל בתיקיית הפרויקט

```bash
cd /workspace/social-apps-data
```

אם אתה מפעיל במחשב שלך ולא בסביבת העבודה הזו, היכנס לתיקייה שבה שמרת את הפרויקט.

### 2. יוצרים סביבת Python מקומית

```bash
python -m venv .venv
```

### 3. מפעילים את הסביבה

ב-Linux/macOS:

```bash
source .venv/bin/activate
```

ב-Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. מתקינים את הספריות

```bash
pip install -r requirements.txt
```

### 5. יוצרים קובץ הגדרות מקומי

```bash
cp .env.example .env
```

בשלב ה-MVP אין חובה למלא טוקנים ב-`.env`, כי מתחילים מהזנה ידנית.

### 6. מריצים את הדשבורד

```bash
streamlit run app.py
```

אחרי ההרצה Streamlit יציג כתובת מקומית, בדרך כלל:

```text
http://localhost:8501
```

פותחים את הכתובת בדפדפן ומתחילים להזין פוסטים/סרטונים דרך הטופס.

### 7. מה קורה בהרצה הראשונה

- הקובץ `data/dashboard.db` נוצר אוטומטית.
- אין צורך ליצור טבלאות ידנית.
- כל פוסט שתזין נשמר ב-SQLite.
- אפשר לעבור בין המסכים דרך תפריט הצד של Streamlit.

---

## איך משתמשים ב-MVP

1. נכנסים למסך הראשי.
2. פותחים את האזור **הוספת פוסט / סרטון ידנית**.
3. מזינים לפחות:
   - תאריך
   - פלטפורמה
   - כותרת
   - צפיות
   - נושא
   - Hook
4. אם יש נתונים נוספים, מוסיפים לייקים, תגובות, שיתופים, שמירות, זמן צפייה, CTR וכו'.
5. לוחצים **שמור פוסט**.
6. עוברים למסכי הניתוח:
   - **Basic Dashboard** — תמונת מצב מהירה.
   - **Advanced Performance** — ניתוח לפי פלטפורמה, נושא, Hook וסוג תוכן.
   - **Insights & Recommendations** — תובנות והמלצות ראשוניות.

---

## מה נשאר לעשות בהמשך

### עדיפות 1 — להפוך את ה-MVP לנוח לשימוש יומי

- להוסיף עריכה של פוסט קיים מתוך הטבלה.
- להוסיף מחיקה בטוחה עם אישור לפני מחיקה.
- להוסיף חיפוש וסינון בטבלת הפוסטים.
- להוסיף יבוא CSV כדי להכניס הרבה פוסטים בבת אחת.
- להוסיף יצוא CSV/Excel לדוחות.

### עדיפות 2 — לשמור היסטוריה אמיתית

- להוסיף snapshots יומיים לכל פלטפורמה.
- לשמור עוקבים, צפיות כוללות וכמות פוסטים לאורך זמן.
- להציג צמיחה שבועית וחודשית.
- להשוות שבוע מול שבוע קודם וחודש מול חודש קודם.

### עדיפות 3 — אוטומציה וחיבור APIs

סדר חיבור מומלץ:

1. YouTube — הכי כדאי להתחיל ממנו כי יש API מסודר יחסית.
2. Facebook Page — דרך Meta Graph API.
3. Instagram Creator/Business — גם דרך Meta Graph API.
4. Threads — בהתאם למגבלות האנליטיקה הזמינות.
5. TikTok — API או CSV, לפי מה שזמין לחשבון.
6. X — כנראה ידני/CSV בהתחלה בגלל מגבלות ועלויות API.

### עדיפות 4 — תובנות מתקדמות

- ציון תוכן חכם יותר לפי צפיות, Engagement, שמירות ועוקבים שנוספו.
- זיהוי פוסטים חריגים לטובה ולרעה.
- ניתוח לפי שעה ויום פרסום.
- ניתוח לפי אורך וידאו.
- המלצות: איזה נושא ליצור שוב, איזה Hook לשכפל, ומה להפסיק לעשות.

### עדיפות 5 — אוטומציה מלאה

- הרצה יומית אוטומטית עם GitHub Actions או n8n.
- גיבוי אוטומטי של `dashboard.db`.
- דוח שבועי אוטומטי.
- דוח חודשי אוטומטי.
- התראות על פוסט חריג שמצליח במיוחד.

---

## נתונים שנשמרים לכל פוסט

### בסיסיים

- date
- platform
- post_id
- post_url
- title
- topic
- hook
- content_type
- views
- avg_watch_time
- created_at
- updated_at

### מתקדמים

- likes
- comments
- shares
- saves
- followers_gained
- clicks
- impressions
- ctr
- video_length
- publish_hour
- publish_day
- cta
- score
- notes

לא חייבים למלא הכל בהתחלה. המבנה מוכן לנתונים עתידיים מ-API.

---

## מסכי הדשבורד

### 1. Basic Dashboard

מסך מהיר שמראה:

- סה״כ צפיות.
- סה״כ פוסטים.
- ממוצע צפיות לפוסט.
- זמן צפייה ממוצע.
- הפוסט הכי חזק.
- הפלטפורמה הכי חזקה.
- Top 10 פוסטים.
- גרף צפיות יומי.

### 2. Advanced Performance

מסך ניתוח שמראה:

- ביצועים לפי פלטפורמה.
- ביצועים לפי נושא.
- ביצועים לפי Hook.
- ביצועים לפי סוג תוכן.
- ביצועים לפי יום פרסום.
- גרף צפיות מול Engagement Rate.

### 3. Insights & Recommendations

מסך תובנות שמנסה לענות:

- איזה פוסט עבד הכי טוב?
- איזה נושא עובד הכי טוב?
- איזה Hook עובד הכי טוב?
- איזו פלטפורמה מביאה הכי הרבה צפיות?
- מה כדאי ליצור יותר?
- מה כדאי לשפר?

---

## שלבי פיתוח הבאים

1. שיפור עריכה ומחיקה של פוסטים מתוך הדשבורד.
2. יבוא CSV כדי להכניס נתונים בבת אחת.
3. חיבור YouTube API ראשון.
4. חיבור Meta Graph API ל-Facebook ו-Instagram.
5. הוספת Snapshots יומיים לחשבונות.
6. אוטומציה יומית עם GitHub Actions או n8n.
7. דוחות שבועיים וחודשיים.
8. שכבת AI Analytics לסיכום תובנות והצעות לתוכן הבא.

---

## סטטוס

```text
Status: MVP
Current Goal: Manual content tracking + basic analytics
Dashboard: Streamlit
Database: SQLite
First Automation Target: YouTube
```
