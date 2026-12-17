"""Review visible floor-level posture after a downward motion event."""

from skills.video_review_runtime.scripts.pose_review import main, reviewed_clip


def review_floor_sequence(frames):
    motion = reviewed_clip(frames)
    by_time = {row["elapsed_s"]: row for row in motion["sampled_positions"]}
    interval = motion["sample_interval_s"]
    follows = []
    for candidate in motion["candidate_times_s"]:
        last = candidate
        stop = "clip_ended"
        for index in range(round(candidate / interval) + 1, motion["samples"]):
            elapsed = index * interval
            position = by_time.get(elapsed)
            if position is None:
                stop = "torso_not_visible"
                break
            if not position["near_floor"] or position["torso_angle_deg"] >= 35:
                stop = "posture_or_position_changed"
                break
            last = elapsed
        follows.append({"candidate_s": candidate, "last_contiguous_floor_level_s": last,
                        "observed_span_s": round(last - candidate, 2), "observation_end": stop})
    return {"candidate_times_s": motion["candidate_times_s"], "floor_level_observations": follows,
            "sample_interval_s": interval, "visible_samples": motion["visible_samples"],
            "samples": motion["samples"]}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("elderly-fall-detection-analysis", lambda: main(video=True, summarize_clip=review_floor_sequence)))
