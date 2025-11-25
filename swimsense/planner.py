
# swimsense/planner.py
from dataclasses import dataclass
from typing import List, Literal

Intensity = Literal["easy", "steady", "moderate", "hard"]


@dataclass
class Segment:
    phase: str
    description: str
    distance_m: int
    intensity: Intensity


@dataclass
class Session:
    name: str
    focus: str
    total_distance_m: int
    est_duration_min: int
    segments: List[Segment]


@dataclass
class UserProfile:
    level: Literal["Beginner", "Intermediate", "Advanced"]
    goal: Literal["Endurance", "Speed", "General fitness"]
    sessions_per_week: int
    session_duration_min: int
    difficulty_adjustment: Literal["Too easy", "About right", "Too hard"] = "About right"


def _base_distance_per_session(level: str, duration: int) -> int:
    """Very rough mapping of distance per session, scaled by duration."""
    if level == "Beginner":
        base = 600
    elif level == "Intermediate":
        base = 1200
    else:
        base = 1800

    # scale roughly linearly around 45 minutes as a baseline
    return int(base * (duration / 45.0))


def _apply_difficulty_adjustment(distance: int, adjustment: str) -> int:
    """Nudge total distance based on how last week felt."""
    factor = 1.0
    if adjustment == "Too easy":
        factor = 1.15
    elif adjustment == "Too hard":
        factor = 0.85
    return int(distance * factor)


def _session_focuses(goal: str, sessions_per_week: int):
    """Return a simple rotation of focuses across the week."""
    if goal == "Endurance":
        base = ["Endurance", "Endurance", "Technique", "Endurance", "Mixed"]
    elif goal == "Speed":
        base = ["Speed", "Speed", "Technique", "Endurance", "Mixed"]
        # keep some endurance in the week
    else:  # General fitness
        base = ["Mixed", "Endurance", "Technique", "Speed", "Mixed"]
    return base[:sessions_per_week]


def _build_segments(total_distance: int, focus: str, level: str) -> List[Segment]:
    """Split a session into warm-up, main set, cool-down."""
    # simple heuristic: warm-up ~20%, main 60%, cool-down 20%
    wu = int(total_distance * 0.2)
    main = int(total_distance * 0.6)
    cd = total_distance - wu - main

    segments: List[Segment] = []

    # Warm up
    if level == "Beginner":
        wu_set = "4 x 25m easy choice, 20s rest"
    else:
        wu_set = "4 x 50m easy freestyle, 20s rest"
    segments.append(Segment("Warm-up", wu_set, wu, "easy"))

    # Main set (very rough templates)
    if focus == "Endurance":
        if level == "Beginner":
            desc = "6 x 50m freestyle @ steady pace, 25s rest"
        else:
            desc = "4 x 100m freestyle @ steady pace, 30s rest"
        intensity: Intensity = "steady"
    elif focus == "Speed":
        if level == "Beginner":
            desc = "8 x 25m fast, 30s rest; easy 25m between"
        else:
            desc = "8 x 50m fast / easy alternating, 30s rest"
        intensity = "hard"
    elif focus == "Technique":
        desc = "Drill-focused lengths (kick, catch-up, fingertip drag) with ample rest"
        intensity = "easy"
    else:  # Mixed
        desc = "Combo of steady 50s, some faster 25s, and easy recovery lengths"
        intensity = "moderate"

    segments.append(Segment("Main set", desc, main, intensity))

    # Cool down
    cd_desc = "Easy swim and choice drills, focus on relaxed stroke and breathing"
    segments.append(Segment("Cool-down", cd_desc, cd, "easy"))

    return segments


def generate_week_plan(profile: UserProfile) -> List[Session]:
    """Generate a simple weekly plan based on the user profile."""
    sessions: List[Session] = []

    base_dist = _base_distance_per_session(
        profile.level, profile.session_duration_min
    )
    adj_dist = _apply_difficulty_adjustment(
        base_dist, profile.difficulty_adjustment
    )
    focuses = _session_focuses(profile.goal, profile.sessions_per_week)

    for i, focus in enumerate(focuses, start=1):
        segments = _build_segments(adj_dist, focus, profile.level)
        session = Session(
            name=f"Session {i}",
            focus=focus,
            total_distance_m=adj_dist,
            est_duration_min=profile.session_duration_min,
            segments=segments,
        )
        sessions.append(session)

    return sessions
