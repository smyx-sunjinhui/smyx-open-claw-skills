"""Estimate a flowering-date baseline from recorded dates."""
from datetime import date, timedelta
from statistics import median

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import iso_date, ordered_records


def configure(parser):
    parser.add_argument("--target-year", required=True, type=bounded(1, 9999, int))
    parser.add_argument("--lookback-years", type=bounded(3, 50, int), default=15)


def summarize(path, target_year, lookback_years):
    rows = ordered_records(path, {"date": iso_date}, minimum=3)
    dates = [observed for (observed,) in rows]
    years = [observed.year for observed in dates]
    if len(set(years)) != len(years) or max(years) >= target_year:
        raise ValueError("Use one observation per year, each earlier than the target year.")
    selected = [observed for observed in dates if observed.year >= target_year - lookback_years]
    if len(selected) < 3:
        raise ValueError("Provide at least three observations within the lookback period.")
    anchor = date(2000, 1, 1)
    offsets = sorted((value.replace(year=2000) - anchor).days for value in selected)
    if offsets[-1] - offsets[0] > 180:
        raise ValueError("Use observations for one flowering season away from the calendar-year boundary.")

    def target_date(offset):
        season_day = anchor + timedelta(days=offset)
        try:
            return date(target_year, season_day.month, season_day.day).isoformat()
        except ValueError:
            return date(target_year, 2, 28).isoformat()

    return {"baseline_date": target_date(round(median(offsets))),
            "historical_earliest_in_target_year": target_date(offsets[0]),
            "historical_latest_in_target_year": target_date(offsets[-1]),
            "observations": len(selected), "years": [item.year for item in selected]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-flowering-date-prediction-analysis", lambda: main('Recorded flowering-date baseline', summarize, configure=configure)))
