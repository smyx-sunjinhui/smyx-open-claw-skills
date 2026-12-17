"""Summarize visible evacuation drill milestones marked by a reviewer."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of, records

PHASES = ("movement_started", "exit_seen", "assembly_seen", "end_seen")


def configure(parser):
    parser.add_argument("--clip-seconds", type=bounded(0.001, 1e8), required=True)


def summarize(path, clip_seconds):
    fields = {"phase": one_of(*PHASES), "time_s": bounded(0, clip_seconds)}
    milestones = dict.fromkeys(PHASES)
    elapsed = []
    previous_position = -1
    previous_time = 0.0
    for phase, seconds in records(path, fields, numeric_only=False, allow_empty=True):
        position = PHASES.index(phase)
        if position <= previous_position or seconds < previous_time:
            raise ValueError("List each observed phase once in phase and timestamp order.")
        if previous_position >= 0:
            elapsed.append({"from_phase": PHASES[previous_position], "to_phase": phase,
                            "elapsed_seconds": round(seconds - previous_time, 3)})
        milestones[phase] = seconds
        previous_position, previous_time = position, seconds
    return {"clip_seconds": clip_seconds, "first_seen_seconds": milestones, "elapsed_between_marks": elapsed}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-trauma-stress-behavior-detection-analysis", lambda: main('Evacuation drill timeline review', summarize, configure=configure)))
