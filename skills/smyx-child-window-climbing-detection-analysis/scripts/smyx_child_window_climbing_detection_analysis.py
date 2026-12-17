"""Review visible upward movement with a wrist near a user-marked ledge."""

from collections import deque

from skills.video_review_runtime.scripts.media_pose import (
    point_in_region, run_clip, visible_midpoint, visible_point,
)


INTERVAL = 0.125


def summarize(frames, *, region):
    recent = deque(maxlen=5)
    events = []
    visible_frames = 0
    for index, frame in enumerate(frames):
        hips = visible_midpoint(frame, (23, 24))
        if hips is None:
            recent.clear()
            continue
        ankles = [visible_point(frame, joint) for joint in (27, 28)]
        wrists = [visible_point(frame, joint) for joint in (15, 16)]
        if any(wrists) and any(ankles):
            visible_frames += 1
        near_ledge = any(wrist is not None and point_in_region(wrist, region) for wrist in wrists)
        if near_ledge and (not events or index * INTERVAL - events[-1]["candidate_s"] > 0.75):
            for t, earlier_hips, earlier_ankles in recent:
                rise = earlier_hips[1] - hips[1]
                foot_rises = [before[1] - current[1] for before, current in zip(earlier_ankles, ankles)
                              if before is not None and current is not None]
                if rise >= 12 and any(delta >= 8 for delta in foot_rises):
                    events.append({"reference_s": t * INTERVAL, "candidate_s": index * INTERVAL,
                                   "hip_rise_frame_pct": round(rise, 1),
                                   "largest_ankle_rise_frame_pct": round(max(foot_rises), 1)})
                    break
        recent.append((index, hips, ankles))
    if visible_frames < 4:
        return {"measurement_state": "visibility_insufficient", "visible_samples": visible_frames,
                "candidate_count": 0, "ledge_candidates": []}
    return {"measurement_state": "reviewed", "visible_samples": visible_frames,
            "candidate_count": len(events), "ledge_candidates": events}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-window-climbing-detection-analysis", lambda: run_clip('Marked-ledge upward movement review', summarize, sample_interval=INTERVAL)))
