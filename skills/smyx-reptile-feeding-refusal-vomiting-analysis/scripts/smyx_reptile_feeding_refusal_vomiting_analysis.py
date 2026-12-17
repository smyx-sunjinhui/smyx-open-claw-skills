"""Report keepers' confirmed outcomes across feeding opportunities."""
from collections import Counter

from skills.video_review_runtime.scripts.measurements import main, one_of
from skills.video_review_runtime.scripts.time_records import iso_date, ordered_records


def summarize(path):
    modes = ("ate", "refused", "unobserved", "regurgitation_reported")
    rows = ordered_records(path, {"date": iso_date, "outcome": one_of(*modes)}, minimum=1)
    counts = Counter(status for _, status in rows)
    outcomes = counts["ate"] + counts["refused"]
    return {"recorded_outcomes": {state: counts[state] for state in modes},
            "accepted_pct_among_observed_offers": round(100 * counts["ate"] / outcomes, 3) if outcomes else None,
            "refusal_dates": [day.isoformat() for day, status in rows if status == "refused"]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-reptile-feeding-refusal-vomiting-analysis", lambda: main('Reviewed reptile feeding outcomes', summarize)))
