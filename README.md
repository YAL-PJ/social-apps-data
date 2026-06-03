# social-apps-data
# Content Performance Dashboard

מערכת אישית לניהול וניתוח ביצועים של תוכן ברשתות חברתיות.

המטרה: לראות במקום אחד את כל הפוסטים, הסרטונים והביצועים שלהם — בצורה פשוטה בהתחלה, ועם ניתוחים מתקדמים בהמשך.

---

# מטרת הפרויקט

היום הנתונים מפוזרים בין:

- YouTube
- Instagram
- Facebook
- TikTok
- X
- Threads

המערכת תרכז את הנתונים בדשבורד אחד, כדי להבין:

- כמה צפיות יש לכל תוכן
- איזה פוסטים עובדים טוב
- איזו פלטפורמה הכי חזקה
- אילו נושאים מצליחים
- אילו הוקים עובדים
- מה כדאי ליצור בהמשך

---

# חזון

המערכת צריכה להיות בנויה בשיטת Zoom:

## רמה 1 – Basic Dashboard

מסך פשוט ואינטואיטיבי.

המטרה:

להבין תוך 5 שניות מה מצב התוכן.

### נתונים מרכזיים

- סה"כ צפיות
- סה"כ סרטונים
- סה"כ פוסטים
- זמן צפייה ממוצע
- Top Post
- Top Platform
- גרף צמיחה יומי

---

## רמה 2 – Performance Lab

מסך ניתוח.

המטרה:

להבין מה עובד.

### ניתוחים

- ביצועים לפי פלטפורמה
- ביצועים לפי נושא
- ביצועים לפי הוק
- ביצועים לפי יום בשבוע
- ביצועים לפי שעה
- Top 10 Posts
- השוואות תקופתיות

---

## רמה 3 – Insights & Recommendations

מסך תובנות.

המטרה:

להבין מה לעשות מחר.

### תובנות

- איזה נושא עובד הכי טוב
- איזה הוק עובד הכי טוב
- אילו פלטפורמות חזקות יותר
- פוסטים חריגים לטובה
- פוסטים חלשים
- מגמות צמיחה
- המלצות תוכן עתידיות
- תחזיות ביצועים

---

# טכנולוגיות

## Backend

- Python

## Dashboard

- Streamlit

## Database

- SQLite

## Data Processing

- Pandas

## Visualizations

- Plotly

## APIs

- YouTube API
- Meta Graph API
- Threads API
- TikTok API (אם יתאפשר)
- X API (אם יתאפשר)

## Infrastructure

- Git
- GitHub
- GitHub Actions
- Environment Variables (.env)

---

# מבנה הפרויקט

```text
content-dashboard/

├── app.py

├── data/
│   └── dashboard.db

├── collectors/
│   ├── youtube.py
│   ├── instagram.py
│   ├── facebook.py
│   ├── tiktok.py
│   ├── threads.py
│   └── x.py

├── pages/
│   ├── 1_basic.py
│   ├── 2_advanced.py
│   └── 3_insights.py

├── utils/
│   ├── database.py
│   ├── analytics.py
│   └── config.py

├── exports/

├── logs/

├── tests/

├── .env

└── README.md
```

---

# מקורות נתונים

## YouTube

נתונים אפשריים:

- Views
- Watch Time
- Average Watch Time
- Subscribers
- Shorts Metrics
- Impressions
- CTR

---

## Instagram

נתונים אפשריים:

- Views
- Reach
- Likes
- Comments
- Shares
- Saves
- Followers

---

## Facebook

נתונים אפשריים:

- Reach
- Engagement
- Followers
- Post Performance

---

## TikTok

נתונים אפשריים:

- Views
- Likes
- Comments
- Shares
- Followers

---

## Threads

נתונים אפשריים:

- Views
- Likes
- Replies
- Shares

---

## X

נתונים אפשריים:

- Impressions
- Likes
- Reposts
- Replies

---

# מודל נתונים

## בסיסי

```text
date
platform
post_id
post_url
title
topic
hook
views
avg_watch_time
created_at
updated_at
```

---

## מתקדם

```text
likes
comments
shares
saves
followers_gained
clicks
ctr
impressions
video_length
publish_hour
publish_day
content_type
voice_type
face_shown
cta
score
```

---

# תובנות עתידיות

## לפי נושא

- ממוצע צפיות
- ממוצע זמן צפייה
- שיעור הצלחה

---

## לפי הוק

- הוקים חזקים
- הוקים חלשים

---

## לפי פלטפורמה

- ביצועים יחסיים
- קצב צמיחה

---

## לפי זמן פרסום

- יום חזק
- שעה חזקה

---

## לפי סוג תוכן

- וידאו
- תמונה
- קרוסלה
- Short
- Reel

---

# שלבי פיתוח

## שלב 1 – תשתית

### מטרות

- הקמת הפרויקט
- יצירת Database
- יצירת Dashboard בסיסי

### משימות

- [ ] יצירת פרויקט Python
- [ ] התקנת Streamlit
- [ ] יצירת SQLite
- [ ] הגדרת GitHub
- [ ] יצירת מבנה תיקיות
- [ ] יצירת Dashboard ריק

---

## שלב 2 – הזנה ידנית

### מטרות

להתחיל לראות נתונים כמה שיותר מהר.

### משימות

- [ ] טופס הוספת פוסט
- [ ] שמירת פוסט ב-DB
- [ ] עריכת פוסט
- [ ] מחיקת פוסט
- [ ] טבלת פוסטים

---

## שלב 3 – Dashboard בסיסי

### משימות

- [ ] סה"כ צפיות
- [ ] סה"כ פוסטים
- [ ] ממוצע צפיות
- [ ] ממוצע זמן צפייה
- [ ] Top Post
- [ ] גרף צמיחה

---

## שלב 4 – Performance Lab

### משימות

- [ ] ניתוח לפי נושא
- [ ] ניתוח לפי הוק
- [ ] ניתוח לפי פלטפורמה
- [ ] ניתוח לפי יום
- [ ] ניתוח לפי שעה
- [ ] דירוג תוכן

---

## שלב 5 – חיבור APIs

סדר עדיפויות:

1. YouTube
2. Facebook
3. Instagram
4. Threads
5. TikTok
6. X

### משימות

- [ ] YouTube Connector
- [ ] Facebook Connector
- [ ] Instagram Connector
- [ ] Threads Connector
- [ ] TikTok Connector
- [ ] X Connector

---

## שלב 6 – תובנות

### משימות

- [ ] זיהוי פוסטים חזקים
- [ ] זיהוי פוסטים חלשים
- [ ] זיהוי נושאים חזקים
- [ ] זיהוי הוקים חזקים
- [ ] זיהוי מגמות
- [ ] המלצות אוטומטיות

---

## שלב 7 – AI Analytics

### משימות

- [ ] סיכום שבועי
- [ ] סיכום חודשי
- [ ] זיהוי דפוסים
- [ ] תחזיות
- [ ] המלצות תוכן

---

## שלב 8 – אוטומציה

### משימות

- [ ] ריצה יומית
- [ ] Snapshot יומי
- [ ] גיבויים
- [ ] דוח שבועי
- [ ] דוח חודשי

---

# MVP ראשון

המטרה:

להגיע במהירות למערכת שימושית.

## MVP כולל

- Dashboard ב-Streamlit
- SQLite
- הזנה ידנית
- Views
- Average Watch Time
- Platform
- Topic
- Hook
- Top Posts
- Growth Chart

---

# עקרונות

1. להתחיל פשוט.
2. לשמור מבנה שמאפשר צמיחה.
3. לבנות שכבות ולא מערכת ענקית בבת אחת.
4. שכל נתון שנאסף היום יוכל לשמש לתובנות בעתיד.
5. להפוך נתונים להחלטות תוכן.

---

# סטטוס נוכחי

```text
Status: Planning

Current Goal:
Build MVP

Primary Stack:
Python + Streamlit + SQLite

First Data Source:
Manual Entry / YouTube

Future Goal:
Multi-platform content intelligence system
```
