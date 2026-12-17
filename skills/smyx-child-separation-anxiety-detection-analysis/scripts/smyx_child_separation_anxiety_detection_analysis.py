"""Departure and Reunion Observation for explicitly selected data."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import ordered_records


def summarize(source):
    rows = ordered_records(source, {"time_s": bounded(0, 86400),
                                     "event": one_of("departure", "return", "resumed_activity")})
    sessions = []
    current = None
    for when, event in rows:
        if event == "departure":
            if current is not None and current["return_s"] is None:
                raise ValueError("Confirm the return before adding another departure.")
            current = {"departure_s": when, "return_s": None, "away_s": None, "resumed_after_return_s": None}
            sessions.append(current)
        elif event == "return":
            if current is None or current["return_s"] is not None:
                raise ValueError("A return requires one open departure.")
            current["return_s"] = when
            current["away_s"] = round(when - current["departure_s"], 3)
        elif current is not None and current["return_s"] is not None and current["resumed_after_return_s"] is None:
            current["resumed_after_return_s"] = round(when - current["return_s"], 3)
    if not sessions:
        raise ValueError("Include at least one departure observation.")
    return {"sessions": sessions}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-separation-anxiety-detection-analysis", lambda: main('Departure and reunion observation', summarize)))
