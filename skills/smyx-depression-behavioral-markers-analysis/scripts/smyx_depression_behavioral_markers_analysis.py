"""Summarize known durations from voluntarily recorded daily activities."""

from collections import Counter, defaultdict

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of, records
from skills.video_review_runtime.scripts.time_records import configure_date_range, iso_date, review_dates


TYPES = ("movement", "outside", "social", "routine", "recreation", "other")
FIELDS = {"date": iso_date, "activity": one_of(*TYPES), "minutes": bounded(0, 1440, parse=int)}


def summarize(path, *, from_date, to_date):
    days = review_dates(from_date, to_date)
    daily = defaultdict(Counter)
    for day, activity, minutes in records(path, FIELDS, numeric_only=False, allow_empty=True):
        if from_date <= day <= to_date:
            daily[day][activity] += minutes
    totals = Counter()
    for day, activity_minutes in daily.items():
        if sum(activity_minutes.values()) > 1440:
            raise ValueError(f"Recorded minutes exceed 24 hours on {day.isoformat()}.")
        totals.update(activity_minutes)
    return {
        "days_with_activity_records": len(daily),
        "days_without_entries": [day.isoformat() for day in days if day not in daily],
        "recorded_minutes": sum(totals.values()),
        "minutes_by_activity": dict(totals),
        "daily_recorded_minutes": [{"date": day.isoformat(), "minutes": sum(daily[day].values())}
                                   for day in sorted(daily)],
    }


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-depression-behavioral-markers-analysis", lambda: main('Daily activity duration review', summarize, configure=configure_date_range)))
