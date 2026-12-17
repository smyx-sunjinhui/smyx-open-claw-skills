"""Summarize visible evidence tagged during review of a pet recording."""

from skills.video_review_runtime.scripts.measurements import bounded, increasing, main, one_of, records

EVIDENCE = ("outflow_visible", "mouth_only", "material_nearby", "unusable")


def summarize(path):
    fields = {"time_s": bounded(0, 1e8), "evidence": one_of(*EVIDENCE)}
    rows = records(path, fields, numeric_only=False, allow_empty=True)
    if not increasing([time for time, _ in rows]):
        raise ValueError("Use one mark per timestamp and enter them in increasing order.")

    counts = dict.fromkeys(EVIDENCE, 0)
    for _, evidence in rows:
        counts[evidence] += 1
    return {"observation_count": len(rows), "counts_by_evidence": counts,
            "visible_outflow_times_s": [time for time, evidence in rows if evidence == "outflow_visible"]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-vomiting-regurgitation-detection-analysis", lambda: main('Pet mouth evidence log', summarize)))
