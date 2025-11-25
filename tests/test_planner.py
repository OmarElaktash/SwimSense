
# tests/test_planner.py
from swimsense.planner import UserProfile, generate_week_plan


def test_generate_week_plan_basic():
    profile = UserProfile(
        level="Beginner",
        goal="Endurance",
        sessions_per_week=2,
        session_duration_min=40,
    )
    plan = generate_week_plan(profile)

    assert len(plan) == 2
    for session in plan:
        assert session.total_distance_m > 0
        assert len(session.segments) == 3
