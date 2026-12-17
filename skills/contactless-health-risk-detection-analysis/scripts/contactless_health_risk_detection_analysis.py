"""Locate exposure and pixel changes in a selected video region."""

import base64
import io

from PIL import Image, ImageChops, ImageStat

from skills.video_review_runtime.scripts.engine import main

INTERVAL = 0.25
FRAME_LIMIT = 120
DIFFERENCE_LEVEL = 12
PROFILE = {
    "title": "Video region quality and change timeline",
    "region": True,
    "video_edge": 160,
    "video_frames": FRAME_LIMIT,
    "video_interval": INTERVAL,
    "preserve_aspect": False,
}


def frame_metrics(frame):
    histogram = frame.histogram()
    size = frame.width * frame.height
    return {
        "mean_luma": round(ImageStat.Stat(frame).mean[0], 1),
        "dark_fraction": round(sum(histogram[:32]) / size, 3),
        "bright_fraction": round(sum(histogram[224:]) / size, 3),
    }


def compare(previous, current):
    size = current.width * current.height
    if previous is None:
        return {"change": "first_sample", "changed_fraction": None}
    increased = ImageChops.subtract(current, previous).histogram()
    decreased = ImageChops.subtract(previous, current).histogram()
    brighter = sum(increased[DIFFERENCE_LEVEL:]) / size
    darker = sum(decreased[DIFFERENCE_LEVEL:]) / size
    if max(brighter, darker) >= 0.75:
        change = "broad_brightening" if brighter > darker else "broad_darkening"
    elif brighter + darker >= 0.01:
        change = "pixel_change"
    else:
        change = "low_change"
    return {"change": change, "changed_fraction": round(brighter + darker, 3)}


def observe(images):
    previous = None
    timeline = []
    for index, encoded in enumerate(images):
        with Image.open(io.BytesIO(base64.b64decode(encoded))) as image:
            frame = image.convert("L")
        timeline.append({"seconds": index * INTERVAL, **frame_metrics(frame), **compare(previous, frame)})
        previous = frame
    return {"analysis_status": "reviewed", "sample_interval_seconds": INTERVAL,
            "frames_sampled": len(timeline), "timeline": timeline}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("contactless-health-risk-detection-analysis", lambda: main(PROFILE, observer=observe)))
