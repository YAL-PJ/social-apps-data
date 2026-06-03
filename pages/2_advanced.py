"""Advanced performance analysis page."""

from __future__ import annotations

import plotly.express as px
import streamlit as st

from utils.analytics import enrich_posts, group_performance
from utils.database import load_posts

st.set_page_config(page_title="Advanced Performance", page_icon="🧪", layout="wide")
st.markdown("<style>.block-container {direction: rtl; text-align: right;}</style>", unsafe_allow_html=True)

st.title("🧪 Advanced Performance")
st.caption("ניתוח לפי פלטפורמה, נושא, Hook וזמן פרסום כדי להבין מה עובד.")

posts = enrich_posts(load_posts())

if posts.empty:
    st.warning("אין נתונים לניתוח עדיין.")
    st.stop()

platforms = st.multiselect("סינון לפי פלטפורמה", sorted(posts["platform"].dropna().unique()), default=sorted(posts["platform"].dropna().unique()))
filtered = posts[posts["platform"].isin(platforms)] if platforms else posts

dimension = st.selectbox("בחר ממד לניתוח", ["platform", "topic", "hook", "content_type", "publish_day"])
performance = group_performance(filtered, dimension)

st.subheader(f"ביצועים לפי {dimension}")
st.dataframe(performance, use_container_width=True, hide_index=True)

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(px.bar(performance, x=dimension, y="views", title="צפיות"), use_container_width=True)
with col2:
    st.plotly_chart(px.bar(performance, x=dimension, y="engagement_rate", title="Engagement Rate ממוצע"), use_container_width=True)

st.subheader("השוואת פוסטים")
st.plotly_chart(
    px.scatter(
        filtered,
        x="views",
        y="engagement_rate",
        size="performance_score",
        color="platform",
        hover_name="title",
        title="צפיות מול Engagement Rate",
    ),
    use_container_width=True,
)
