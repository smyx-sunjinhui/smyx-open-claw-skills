"""Measure the visible outline of a dark foreground on a light background."""

from PIL import ImageFilter

from skills.video_review_runtime.scripts.measurements import bounded
from skills.video_review_runtime.scripts.photo_regions import main


def configure(parser):
    parser.add_argument("--dark-cutoff", required=True, type=bounded(1, 254, int))


def largest_region(mask):
    width, height = mask.size
    remaining = bytearray(mask.tobytes())
    best = None
    for index in range(len(remaining)):
        if not remaining[index]:
            continue
        pending = [index]
        remaining[index] = 0
        left, top, right, bottom = width, height, 0, 0
        count = 0
        while pending:
            pixel = pending.pop()
            y, x = divmod(pixel, width)
            left, top = min(left, x), min(top, y)
            right, bottom = max(right, x + 1), max(bottom, y + 1)
            count += 1
            adjacent = []
            if x > 0:
                adjacent.append(pixel - 1)
            if x < width - 1:
                adjacent.append(pixel + 1)
            if y > 0:
                adjacent.append(pixel - width)
            if y < height - 1:
                adjacent.append(pixel + width)
            for neighbor in adjacent:
                if remaining[neighbor]:
                    remaining[neighbor] = 0
                    pending.append(neighbor)
        if best is None or count > best[0]:
            best = count, left, top, right, bottom
    return best


def inspect(patch, *, photo, selected_region, dark_cutoff):
    patch.thumbnail((384, 384))
    gray = patch.convert("L").filter(ImageFilter.MedianFilter(3))
    mask = gray.point([255 if tone <= dark_cutoff else 0 for tone in range(256)])
    result = {"selected_region_pct": selected_region, "dark_foreground_pct": 0.0,
              "outline_box_pct": None, "box_width_to_height": None,
              "observation": "foreground_not_separable"}
    foreground = largest_region(mask)
    if foreground is None:
        return result
    count, left, top, right, bottom = foreground
    coverage = count / (mask.width * mask.height)
    result["dark_foreground_pct"] = round(coverage * 100, 2)
    if not 0.03 <= coverage <= 0.80 or left == 0 or top == 0 or right == mask.width or bottom == mask.height:
        return result
    result["outline_box_pct"] = [round(100 * left / mask.width, 2), round(100 * top / mask.height, 2),
                                 round(100 * right / mask.width, 2), round(100 * bottom / mask.height, 2)]
    result["box_width_to_height"] = round((right - left) / (bottom - top), 3)
    result["observation"] = "dark_foreground_measured"
    return result


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-pet-stool-morphology-recognition-analysis", lambda: main('Pet waste photograph outline review', inspect, configure)))
