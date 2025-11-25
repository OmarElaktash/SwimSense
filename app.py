
# app.py
import streamlit as st

from swimsense.planner import UserProfile, generate_week_plan

st.set_page_config(page_title="SwimSense", page_icon="🏊", layout="centered")

st.title("SwimSense – Adaptive Swim Session Planner")

st.markdown(
    "Plan a week of swim sessions tailored to your level, goals "
    "and how hard last week felt."
)

with st.sidebar:
    st.header("Your details")
    level = st.selectbox("Level", ["Beginner", "Intermediate", "Advanced"])
    goal = st.selectbox(
        "Primary goal",
        ["Endurance", "Speed", "General fitness"],
    )
    sessions = st.slider(
        "Sessions per week",
        min_value=1,
        max_value=5,
        value=3,
    )
    duration = st.slider(
        "Approx session duration (minutes)",
        min_value=20,
        max_value=90,
        value=45,
        step=5,
    )
    difficulty = st.selectbox(
        "Last week felt…",
        ["Too easy", "About right", "Too hard"],
        index=1,
        help="This helps SwimSense nudge volume up or down.",
    )

if st.button("Generate weekly plan"):
    profile = UserProfile(
        level=level,
        goal=goal,
        sessions_per_week=sessions,
        session_duration_min=duration,
        difficulty_adjustment=difficulty,
    )
    plan = generate_week_plan(profile)

    st.subheader("Your weekly plan")

    for session in plan:
        with st.expander(f"{session.name} – {session.focus} focus"):
            st.write(
                f"**Estimated distance:** ~{session.total_distance_m} m  "
                f"· **Estimated time:** ~{session.est_duration_min} min"
            )
            for seg in session.segments:
                st.markdown(
                    f"- **{seg.phase}** ({seg.intensity}): "
                    f"{seg.description} (~{seg.distance_m} m)"
                )
else:
    st.info(
        "Set your details in the sidebar, then click "
        "**Generate weekly plan**."
    )
