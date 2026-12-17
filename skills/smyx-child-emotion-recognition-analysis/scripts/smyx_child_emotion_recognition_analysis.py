"""Index short intervals above a user-selected digital audio level."""

import argparse
import json
from math import ceil
from pathlib import Path
import sys
import wave

from skills.video_review_runtime.scripts.audio_samples import read_windows
from skills.video_review_runtime.scripts.measurements import bounded

ALLOWED_GAP_SECONDS = 0.08


def summarize(path, *, threshold_db, min_seconds):
    rate, frames, windows = read_windows(path)
    minimum_frames = ceil(min_seconds * rate)
    max_gap = round(ALLOWED_GAP_SECONDS * rate)
    intervals = []
    start = end = None
    peak = None

    for left, right, level in windows:
        if level < threshold_db:
            continue
        if end is None or left - end > max_gap:
            if end is not None:
                intervals.append((start, end, peak))
            start = left
            peak = level
        end = right
        peak = max(peak, level)

    if end is not None:
        intervals.append((start, end, peak))
    results = [{"start_s": round(left / rate, 4), "end_s": round(right / rate, 4),
                "peak_window_dbfs": round(level, 1)}
               for left, right, level in intervals if right - left >= minimum_frames]
    return {"analysis_status": "reviewed", "duration_s": round(frames / rate, 4),
            "level_threshold_dbfs": threshold_db, "interval_count": len(results), "intervals": results}


def main():
    parser = argparse.ArgumentParser(description="Recording sound-level intervals")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--threshold-db", type=bounded(-70, -3), default=-32.0)
    parser.add_argument("--min-seconds", type=bounded(0.04, 5), default=0.12)
    parser.add_argument("--consent", action="store_true")
    args = parser.parse_args()
    if not args.consent:
        parser.error("Ask for explicit approval before reading the recording.")
    try:
        answer = summarize(args.input, threshold_db=args.threshold_db, min_seconds=args.min_seconds)
    except (ValueError, OSError, EOFError, wave.Error) as error:
        print(str(error) or "Read a local 16-bit PCM WAV recording.", file=sys.stderr)
        return 1
    print(json.dumps(answer, ensure_ascii=False, allow_nan=False))
    return 0


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-child-emotion-recognition-analysis", lambda: main()))
