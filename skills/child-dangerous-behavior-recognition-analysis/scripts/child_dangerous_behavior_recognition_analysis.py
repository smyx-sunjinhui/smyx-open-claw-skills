"""Find sustained entries of two visible ankles into an image rectangle."""

from math import ceil

from skills.video_review_runtime.scripts.media_pose import point_in_region, run_clip, visible_point

INTERVAL = 0.125
CROSSING_SECONDS = 0.75


def summarize(frames, *, region, min_seconds):
    confirmation_samples = ceil(min_seconds / INTERVAL) + 1
    entries = []
    counts = dict.fromkeys(("inside", "outside", "partial", "unusable"), 0)
    last_outside = None
    run_start = None
    first_usable = None
    for index, frame in enumerate(frames):
        seconds = index * INTERVAL
        ankles = [visible_point(frame, joint) for joint in (27, 28)]
        if any(ankle is None for ankle in ankles):
            counts["unusable"] += 1
            last_outside = run_start = None
            continue

        inside = sum(point_in_region(ankle, region) for ankle in ankles)
        state = ("outside", "partial", "inside")[inside]
        counts[state] += 1
        if first_usable is None:
            first_usable = state

        if state == "outside":
            last_outside = seconds
        if state != "inside":
            run_start = None
            continue
        if run_start is None:
            run_start = index
        start_seconds = run_start * INTERVAL
        if (index - run_start + 1 == confirmation_samples and last_outside is not None
                and start_seconds - last_outside <= CROSSING_SECONDS):
            entries.append({"entry_s": start_seconds, "confirmed_s": seconds,
                            "last_visible_outside_s": last_outside})

    visible = counts["inside"] + counts["outside"] + counts["partial"]
    return {"measurement_state": "reviewed" if visible >= confirmation_samples else "insufficient_view",
            "joint_sample_counts": counts, "first_usable_state": first_usable,
            "entry_count": len(entries), "entries": entries, "region": list(region)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("child-dangerous-behavior-recognition-analysis", lambda: run_clip('Marked area entry review', summarize, dwell=True, sample_interval=INTERVAL)))
