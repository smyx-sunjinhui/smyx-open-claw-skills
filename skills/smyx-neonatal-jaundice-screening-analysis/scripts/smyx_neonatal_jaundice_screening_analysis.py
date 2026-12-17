"""Compare the decoded color of selected patches under comparable light."""

from pathlib import Path

from PIL import ImageStat

from skills.phone_vision_runtime.scripts.runner import read_photo
from skills.video_review_runtime.scripts.photo_regions import crop, main, region


def configure(parser):
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--neutral", type=region, required=True)


def sample(patch):
    rgb = ImageStat.Stat(patch).median
    histogram = patch.convert("L").histogram()
    limit = patch.width * patch.height / 2
    clipped = sum(histogram[:32]) >= limit or sum(histogram[240:]) >= limit
    return rgb, clipped


def subtract(left, right):
    return [main_channel - reference_channel for main_channel, reference_channel in zip(left, right)]


def comparable_neutral(before, after, before_clipped, after_clipped):
    return (not before_clipped and not after_clipped and
            max(before) - min(before) <= 20 and max(after) - min(after) <= 20 and
            max(abs(value) for value in subtract(after, before)) <= 18)


def inspect(current, *, photo, selected_region, baseline, neutral):
    left, top, right, bottom = selected_region
    ref_left, ref_top, ref_right, ref_bottom = neutral
    if max(left, ref_left) < min(right, ref_right) and max(top, ref_top) < min(bottom, ref_bottom):
        raise ValueError("Select non-overlapping patches for the target and neutral card.")

    previous = read_photo(baseline)
    if previous.size != photo.size:
        raise ValueError("Use two images with the same displayed dimensions and framing.")
    before, before_clipped = sample(crop(previous, selected_region))
    after, after_clipped = sample(current)
    neutral_before, ref_before_clipped = sample(crop(previous, neutral))
    neutral_after, ref_after_clipped = sample(crop(photo, neutral))

    difference = None
    if not comparable_neutral(neutral_before, neutral_after, ref_before_clipped, ref_after_clipped):
        state = "reference_inconsistent"
    elif before_clipped or after_clipped:
        state = "target_exposure_unusable"
    else:
        state = "comparable_reference"
        difference = subtract(subtract(after, neutral_after), subtract(before, neutral_before))
    return {"comparison_state": state, "target_rgb_before": before, "target_rgb_after": after,
            "neutral_rgb_before": neutral_before, "neutral_rgb_after": neutral_after,
            "reference_relative_rgb_change": difference}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-neonatal-jaundice-screening-analysis", lambda: main('Paired photo color and lighting review', inspect, configure)))
