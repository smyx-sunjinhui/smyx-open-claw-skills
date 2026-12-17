"""Measure display color in two explicitly selected regions of one photo."""

from PIL import ImageStat

from skills.video_review_runtime.scripts.photo_regions import crop, main, region


def configure(parser):
    parser.add_argument("--reference", type=region, required=True)


def summarize_patch(patch):
    histogram = patch.convert("L").histogram()
    pixels = patch.width * patch.height
    return {"median_rgb": ImageStat.Stat(patch).median,
            "dark_fraction": round(sum(histogram[:32]) / pixels, 3),
            "bright_fraction": round(sum(histogram[224:]) / pixels, 3)}


def inspect(target, *, photo, selected_region, reference):
    left, top, right, bottom = selected_region
    ref_left, ref_top, ref_right, ref_bottom = reference
    if max(left, ref_left) < min(right, ref_right) and max(top, ref_top) < min(bottom, ref_bottom):
        raise ValueError("Select a non-overlapping reference patch.")
    target_stats = summarize_patch(target)
    reference_stats = summarize_patch(crop(photo, reference))
    ref_rgb = reference_stats["median_rgb"]
    ref_quality = "usable_reference"
    if max(reference_stats["dark_fraction"], reference_stats["bright_fraction"]) >= 0.50:
        ref_quality = "reference_too_dark_or_bright"
    elif max(ref_rgb) - min(ref_rgb) > 24:
        ref_quality = "reference_color_cast"
    difference = None
    if ref_quality == "usable_reference":
        difference = [value - baseline for value, baseline in zip(target_stats["median_rgb"], ref_rgb)]
    return {"target": target_stats, "reference": reference_stats, "quality": ref_quality,
            "target_minus_reference_rgb": difference}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("tcm-constitution-recognition-analysis", lambda: main('Photo appearance and lighting comparison', inspect, configure)))
