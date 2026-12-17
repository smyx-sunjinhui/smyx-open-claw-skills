"""Summarize mouth contact and body contact in a reviewed aquarium timeline."""

from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import state_totals, status_windows

LABELS = ("mouth_contact", "flank_contact", "clear_separation", "unclear")


def summarize(source):
    rows = status_windows(source, LABELS)
    events = []
    for start, end, state in rows:
        if state not in LABELS[:2]:
            continue
        if events and events[-1]["contact"] == state and events[-1]["end_s"] == start:
            events[-1]["end_s"] = end
        else:
            events.append({"contact": state, "start_s": start, "end_s": end})
    return {**state_totals(rows, LABELS), "visible_contacts": events}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-fish-flashing-scraping-detection-analysis", lambda: main('Aquarium boundary contact log', summarize)))
