"""Compare user-reviewed schedule times and confirmation times."""
from datetime import datetime

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def configure(parser):
    parser.add_argument("--review-delay-min", type=bounded(0, 1440), default=30)


def aware_time(text):
    value = datetime.fromisoformat(text)
    if value.utcoffset() is None:
        raise ValueError("Add the time-zone offset to each timestamp.")
    return value


def optional_confirmation(text):
    return aware_time(text) if text else None


def summarize(path, review_delay_min):
    rows = ordered_records(path, {"scheduled_at": aware_time,
                                  "confirmed_at": optional_confirmation}, minimum=1)
    pending = []
    late = []
    for index, (scheduled, actual) in enumerate(rows, start=2):
        if actual is None:
            pending.append(index)
            continue
        if actual.utcoffset() != scheduled.utcoffset():
            raise ValueError("Use the same offset for both timestamps in a row.")
        minutes = (actual - scheduled).total_seconds() / 60
        if minutes > review_delay_min:
            late.append({"csv_line": index, "minutes_late": round(minutes, 2)})
    return {"scheduled_rows": len(rows), "confirmed_rows": len(rows) - len(pending),
            "unconfirmed_csv_lines": pending, "late_confirmations": late}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-elderly-medication-compliance-analysis", lambda: main('Self-confirmed schedule log', summarize, configure=configure)))
