"""Review anonymous two-speaker interval annotations."""

from skills.video_review_runtime.scripts.measurements import bounded, main, one_of, records

SPEAKERS = ("A", "B")


def summarize(source):
    seconds = bounded(0, 86400)
    rows = records(source, {"start_s": seconds, "end_s": seconds, "speaker": one_of(*SPEAKERS)}, numeric_only=False)
    tracks = {speaker: [] for speaker in SPEAKERS}
    for start, end, who in rows:
        track = tracks[who]
        if end <= start or (track and start < track[-1][1]):
            raise ValueError("Use ordered, non-overlapping intervals within each speaker track.")
        track.append((start, end))
    first, second = (tracks[who] for who in SPEAKERS)
    overlap = []
    a = b = 0
    while a < len(first) and b < len(second):
        first_start, first_end = first[a]
        second_start, second_end = second[b]
        start, end = max(first_start, second_start), min(first_end, second_end)
        if end > start:
            overlap.append({"start_s": start, "end_s": end})
        if first_end <= second_end:
            a += 1
        if second_end <= first_end:
            b += 1
    spoken = {who: round(sum(end - start for start, end in track), 3)
              for who, track in tracks.items()}
    return {"marked_seconds": spoken, "intervals_by_speaker": {who: len(track) for who, track in tracks.items()},
            "overlap_seconds": round(sum(w["end_s"] - w["start_s"] for w in overlap), 3),
            "overlap_windows": overlap}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-social-interaction-analysis-analysis", lambda: main('Anonymous dialogue overlap review', summarize)))
