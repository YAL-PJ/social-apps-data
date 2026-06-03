"""Basic dashboard page."""

from __future__ import annotations

import streamlit as st

from utils.analytics import enrich_posts, summary_metrics, top_posts
from utils.database import load_posts

st.set_page_config(page_title="Basic Dashboard", page_icon="📈", layout="wide")
st.markdown("<style>.block-container {direction: rtl; text-align: right;}</style>", unsafe_allow_html=True)

st.title("📈 Basic Dashboard")
st.caption("מסך שמראה תוך כמה שניות מה מצב התוכן.")

posts = enrich_posts(load_posts())
metrics = summary_metrics(posts)

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("סה״כ צפיות", f"{metrics['total_views']:,}")
col2.metric("סה״כ פוסטים", f"{metrics['total_posts']:,}")
col3.metric("ממוצע צפיות", f"{metrics['avg_views']:,}")
col4.metric("זמן צפייה ממוצע", f"{metrics['avg_watch_time']} שנ׳")
col5.metric("פלטפורמה מובילה", metrics["top_platform"])

if posts.empty:
    st.warning("אין נתונים להצגה עדיין.")
else:
    st.subheader("Top 10 פוסטים")
    st.dataframe(
        top_posts(posts)[["date", "platform", "title", "views", "likes", "comments", "shares", "engagement_rate"]],
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("צפיות יומיות")
    st.line_chart(posts.groupby(posts["date"].dt.date)["views"].sum().sort_index())
