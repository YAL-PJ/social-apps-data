"""Main Streamlit entry point for the content performance dashboard."""

from __future__ import annotations

import streamlit as st

from utils.analytics import enrich_posts, summary_metrics, top_posts
from utils.database import init_db, load_posts, upsert_post
from utils.config import CONTENT_TYPES, SUPPORTED_PLATFORMS

st.set_page_config(
    page_title="Content Performance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .block-container {direction: rtl; text-align: right;}
    [data-testid="stMetric"] {direction: rtl; text-align: right;}
    </style>
    """,
    unsafe_allow_html=True,
)


def render_manual_entry() -> None:
    """Render a manual post entry form for the MVP."""
    with st.expander("➕ הוספת פוסט / סרטון ידנית", expanded=False):
        with st.form("post_form", clear_on_submit=True):
            col1, col2, col3 = st.columns(3)
            with col1:
                date = st.date_input("תאריך פרסום")
                platform = st.selectbox("פלטפורמה", SUPPORTED_PLATFORMS)
                content_type = st.selectbox("סוג תוכן", CONTENT_TYPES)
            with col2:
                title = st.text_input("כותרת", placeholder="לדוגמה: איך לבנות דשבורד תוכן")
                topic = st.text_input("נושא", placeholder="לדוגמה: אוטומציה")
                hook = st.text_input("Hook", placeholder="לדוגמה: 3 טעויות שעולות לך בצפיות")
            with col3:
                post_id = st.text_input("Post ID (אופציונלי)")
                post_url = st.text_input("קישור לפוסט (אופציונלי)")
                publish_hour = st.number_input("שעת פרסום", min_value=0, max_value=23, value=12)

            metric_cols = st.columns(6)
            with metric_cols[0]:
                views = st.number_input("צפיות", min_value=0, value=0)
            with metric_cols[1]:
                avg_watch_time = st.number_input("זמן צפייה ממוצע בשניות", min_value=0.0, value=0.0, step=0.5)
            with metric_cols[2]:
                likes = st.number_input("לייקים", min_value=0, value=0)
            with metric_cols[3]:
                comments = st.number_input("תגובות", min_value=0, value=0)
            with metric_cols[4]:
                shares = st.number_input("שיתופים", min_value=0, value=0)
            with metric_cols[5]:
                saves = st.number_input("שמירות", min_value=0, value=0)

            more_cols = st.columns(5)
            with more_cols[0]:
                followers_gained = st.number_input("עוקבים שנוספו", min_value=0, value=0)
            with more_cols[1]:
                clicks = st.number_input("קליקים", min_value=0, value=0)
            with more_cols[2]:
                impressions = st.number_input("Impressions", min_value=0, value=0)
            with more_cols[3]:
                ctr = st.number_input("CTR %", min_value=0.0, value=0.0, step=0.1)
            with more_cols[4]:
                video_length = st.number_input("אורך וידאו בשניות", min_value=0.0, value=0.0, step=1.0)

            cta = st.text_input("CTA", placeholder="לדוגמה: עקבו לעוד טיפים")
            notes = st.text_area("הערות", placeholder="מה ניסיתי בפוסט הזה? מה כדאי לזכור?")
            submitted = st.form_submit_button("שמור פוסט")

            if submitted:
                if not title.strip():
                    st.error("חייבים להזין כותרת.")
                    return
                upsert_post(
                    {
                        "date": date.isoformat(),
                        "platform": platform,
                        "post_id": post_id.strip() or None,
                        "post_url": post_url.strip() or None,
                        "title": title.strip(),
                        "topic": topic.strip(),
                        "hook": hook.strip(),
                        "content_type": content_type,
                        "views": int(views),
                        "avg_watch_time": float(avg_watch_time),
                        "likes": int(likes),
                        "comments": int(comments),
                        "shares": int(shares),
                        "saves": int(saves),
                        "followers_gained": int(followers_gained),
                        "clicks": int(clicks),
                        "impressions": int(impressions),
                        "ctr": float(ctr),
                        "video_length": float(video_length),
                        "publish_hour": int(publish_hour),
                        "publish_day": date.strftime("%A"),
                        "cta": cta.strip(),
                        "notes": notes.strip(),
                    }
                )
                st.success("הפוסט נשמר בהצלחה.")
                st.rerun()


def render_fetch_panel() -> None:
    """Sidebar panel to trigger an on-demand API fetch."""
    with st.sidebar:
        st.header("🔄 עדכון נתונים")
        st.caption("מושך נתונים עדכניים מהפלטפורמות ישירות לדשבורד.")

        platform_choice = st.selectbox(
            "פלטפורמה לעדכון",
            ["YouTube", "Instagram", "Facebook", "כולן"],
            key="fetch_platform",
        )

        if st.button("משוך נתונים עכשיו", type="primary"):
            with st.spinner("מתחבר ל-API…"):
                results = []

                def _run(name: str, fn):
                    try:
                        r = fn()
                        results.append((name, r.message, r.posts_imported > 0 or "Connector not" not in r.message))
                    except Exception as exc:
                        results.append((name, str(exc), False))

                if platform_choice in ("YouTube", "כולן"):
                    from collectors.youtube import fetch_posts as yt_fetch
                    _run("YouTube", yt_fetch)
                if platform_choice in ("Instagram", "כולן"):
                    from collectors.instagram import fetch_posts as ig_fetch
                    _run("Instagram", ig_fetch)
                if platform_choice in ("Facebook", "כולן"):
                    from collectors.facebook import fetch_posts as fb_fetch
                    _run("Facebook", fb_fetch)

            for name, msg, ok in results:
                if ok:
                    st.success(f"**{name}**: {msg}")
                else:
                    st.warning(f"**{name}**: {msg}")

            if any(ok for _, _, ok in results):
                st.rerun()

        st.divider()
        st.caption("הסקרייפר האוטומטי רץ פעמיים ביום דרך `scheduler.py`.")


def main() -> None:
    """Render the MVP dashboard overview."""
    init_db()
    render_fetch_panel()
    st.title("📊 Content Performance Dashboard")
    st.caption("דשבורד אישי שמרכז ביצועי פוסטים וסרטונים מכל הפלטפורמות במקום אחד.")

    render_manual_entry()

    posts = enrich_posts(load_posts())
    metrics = summary_metrics(posts)

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("סה״כ צפיות", f"{metrics['total_views']:,}")
    col2.metric("סה״כ פוסטים", f"{metrics['total_posts']:,}")
    col3.metric("ממוצע צפיות לפוסט", f"{metrics['avg_views']:,}")
    col4.metric("זמן צפייה ממוצע", f"{metrics['avg_watch_time']} שנ׳")

    insight_cols = st.columns(2)
    insight_cols[0].info(f"🏆 הפוסט הכי חזק: {metrics['top_post']}")
    insight_cols[1].info(f"🚀 הפלטפורמה הכי חזקה: {metrics['top_platform']}")

    if posts.empty:
        st.warning("אין עדיין נתונים. הוסף פוסט ידנית כדי להתחיל לראות גרפים ותובנות.")
        return

    chart_cols = st.columns(2)
    with chart_cols[0]:
        st.subheader("צפיות לפי פלטפורמה")
        st.bar_chart(posts.groupby("platform")["views"].sum())
    with chart_cols[1]:
        st.subheader("צפיות לאורך זמן")
        daily_views = posts.groupby(posts["date"].dt.date)["views"].sum().sort_index()
        st.line_chart(daily_views)

    st.subheader("Top Posts")
    display_columns = [
        "date",
        "platform",
        "title",
        "topic",
        "hook",
        "views",
        "engagement_rate",
        "performance_score",
    ]
    st.dataframe(top_posts(posts)[display_columns], use_container_width=True, hide_index=True)


if __name__ == "__main__":
    main()
