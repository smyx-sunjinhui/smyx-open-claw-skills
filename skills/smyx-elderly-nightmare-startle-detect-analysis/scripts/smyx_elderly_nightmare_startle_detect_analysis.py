"""Locate candidate abrupt changes in an approved acceleration record."""
from math import dist

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records

MAX_SAMPLE_GAP_S = 0.1
MARK_MERGE_GAP_S = 0.2


def configure(parser):
    parser.add_argument("--threshold-g-per-s", type=bounded(0.1, 1000), required=True)


def summarize(source, *, threshold_g_per_s):
    acc = bounded(-32, 32)
    rows = ordered_records(source, {"time_s": bounded(0, 86400),
                                    "ax_g": acc, "ay_g": acc, "az_g": acc})
    events = []
    latest = None
    gaps = 0
    for (previous, *start), (elapsed, *end) in zip(rows, rows[1:]):
        delta = elapsed - previous
        if delta > MAX_SAMPLE_GAP_S + 1e-9:
            gaps += 1
            latest = None
            continue
        rate = dist(start, end) / delta
        if rate < threshold_g_per_s:
            continue
        if latest is None or elapsed - latest["last_mark_s"] > MARK_MERGE_GAP_S + 1e-9:
            latest = {"first_mark_s": elapsed, "last_mark_s": elapsed, "peak_g_per_s": rate}
            events.append(latest)
        else:
            latest["last_mark_s"] = elapsed
            latest["peak_g_per_s"] = max(latest["peak_g_per_s"], rate)
    for event in events:
        event["peak_g_per_s"] = round(event["peak_g_per_s"], 3)
    return {"samples": len(rows), "data_gaps": gaps, "threshold_g_per_s": threshold_g_per_s,
            "candidate_events": events}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-elderly-nightmare-startle-detect-analysis", lambda: main('Abrupt acceleration change review', summarize, configure=configure)))
