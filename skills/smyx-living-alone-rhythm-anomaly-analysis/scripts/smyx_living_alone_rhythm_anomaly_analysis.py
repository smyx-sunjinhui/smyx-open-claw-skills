"""Compare logged daily activity times with supplied reference times."""
from datetime import time

from skills.video_review_runtime.scripts.measurements import bounded, main, records
from skills.video_review_runtime.scripts.time_records import iso_date


def clock(text):
    value = time.fromisoformat(text)
    if text != value.isoformat(timespec="minutes"):
        raise ValueError("Use a local time in HH:MM form.")
    return value.hour * 60 + value.minute


def name(text):
    if not 0 < len(text) <= 64 or not text.isprintable():
        raise ValueError("Use a printable event label up to 64 characters.")
    return text


def configure(parser):
    parser.add_argument("--review-deviation-min", required=True, type=bounded(0, 720))


def summarize(path, review_deviation_min):
    fields = {"date": iso_date, "event": name, "observed": clock, "reference": clock}
    seen = set()
    result = []
    for day, event, observed, reference in records(path, fields, numeric_only=False):
        key = (day, event)
        if key in seen:
            raise ValueError("List one observation per date and event.")
        seen.add(key)
        deviation = (observed - reference + 720) % 1440 - 720
        result.append({"date": day.isoformat(), "event": event, "offset_min": deviation,
                       "outside_review_band": abs(deviation) > review_deviation_min})
    return {"events": sorted(result, key=lambda r: (r["date"], r["event"]))}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-living-alone-rhythm-anomaly-analysis", lambda: main('Daily log and reference-time comparison', summarize, configure=configure)))
