"""Insights and recommendations page."""

from __future__ import annotations

import streamlit as st

from utils.analytics import enrich_posts, group_performance, top_posts
from utils.database import load_posts

st.set_page_config(page_title="Insights", page_icon="💡", layout="wide")
st.markdown("<style>.block-container {direction: rtl; text-align: right;}</style>", unsafe_allow_html=True)

st.title("💡 Insights & Recommendations")
st.caption("תובנות פשוטות שמתרגמות את הדאטה להחלטות תוכן.")

posts = enrich_posts(load_posts())

if posts.empty:
    st.warning("אין עדיין מספיק נתונים לתובנות.")
    st.stop()

best_posts = top_posts(posts, 3)
best_topic = group_performance(posts, "topic").head(1)
best_hook = group_performance(posts, "hook").head(1)
best_platform = group_performance(posts, "platform").head(1)

st.subheader("מה עובד עכשיו?")
if not best_posts.empty:
    st.success(f"הפוסט הכי חזק הוא: {best_posts.iloc[0]['title']} עם {int(best_posts.iloc[0]['views']):,} צפיות.")
if not best_topic.empty:
    st.info(f"הנושא החזק ביותר כרגע: {best_topic.iloc[0]['topic']}.")
if not best_hook.empty:
    st.info(f"ה-Hook החזק ביותר כרגע: {best_hook.iloc[0]['hook']}.")
if not best_platform.empty:
    st.info(f"הפלטפורמה שמביאה הכי הרבה צפיות: {best_platform.iloc[0]['platform']}.")

st.subheader("פוסטים חריגים לטובה")
st.dataframe(best_posts[["platform", "title", "topic", "hook", "views", "performance_score"]], use_container_width=True, hide_index=True)

st.subheader("המלצות פעולה")
recommendations = []
if not best_topic.empty:
    recommendations.append(f"ליצור עוד תוכן סביב הנושא: {best_topic.iloc[0]['topic']}.")
if not best_hook.empty:
    recommendations.append(f"לבדוק וריאציות נוספות ל-Hook: {best_hook.iloc[0]['hook']}.")
if posts["engagement_rate"].mean() < 3:
    recommendations.append("להוסיף CTA ברור יותר כדי לשפר תגובות, שמירות ושיתופים.")
if posts["avg_watch_time"].mean() < 5:
    recommendations.append("לבדוק פתיחות קצרות וחזקות יותר כי זמן הצפייה הממוצע נמוך.")

for recommendation in recommendations or ["צריך עוד נתונים כדי לייצר המלצות אמינות."]:
    st.write(f"- {recommendation}")
