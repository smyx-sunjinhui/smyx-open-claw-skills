"""Pet trigger observation log from reviewed observations."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import ordered_records, ordered_windows


ENVIRONMENT = ("door", "visitor", "noise")
OBSERVATIONS = ("vocal_activity", "settled")


def summarize(source):
    samples = ordered_records(source, {"time_s": bounded(0, 86400), "event": one_of(*ENVIRONMENT, *OBSERVATIONS)})
    trigger = None
    matches = []
    unmatched = 0
    for second, event in samples:
        if event in ENVIRONMENT:
            trigger = (second, event)
        elif trigger is not None and second - trigger[0] <= 30:
            matches.append({"event": event, "trigger": trigger[1], "delay_s": round(second - trigger[0], 3)})
        else:
            unmatched += 1
    return {"matches": matches, "unmatched_observations": unmatched}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("pet-calming-trigger-analysis", lambda: main('Pet trigger observation log', summarize)))
