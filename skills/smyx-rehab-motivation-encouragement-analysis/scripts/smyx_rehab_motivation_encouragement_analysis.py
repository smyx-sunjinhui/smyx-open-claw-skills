"""Summarize personal practice against a user-entered daily goal."""
from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import iso_date, ordered_records


def summarize(path):
    rows = ordered_records(path, {"date": iso_date, "practiced_min": bounded(0, 1440),
                                  "target_min": bounded(0.01, 1440)}, minimum=1)
    return {"logged_days": len(rows), "actual_minutes": round(sum(row[1] for row in rows), 3),
            "target_minutes": round(sum(row[2] for row in rows), 3),
            "dates_at_goal": [day.isoformat() for day, actual, goal in rows if actual >= goal],
            "daily_target_difference_min": {day.isoformat(): round(actual - goal, 3)
                                            for day, actual, goal in rows}}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-rehab-motivation-encouragement-analysis", lambda: main('Selected practice record review', summarize)))
