"""Calculate an NDVI grid from aligned nonnegative reflectance values."""
from skills.video_review_runtime.scripts.measurements import bounded, main, records


def summarize(path):
    integer = bounded(0, 999, int)
    reflectance = bounded(0, 1)
    samples = records(path, {"row": integer, "column": integer, "red": reflectance, "near_ir": reflectance})
    cells = {}
    valid = []
    for row, column, red, near_ir in samples:
        key = (row, column)
        if key in cells:
            raise ValueError("Each grid cell may appear only once.")
        denominator = near_ir + red
        value = round((near_ir - red) / denominator, 6) if denominator else None
        cells[key] = value
        if value is not None:
            valid.append(value)
    height = max(row for row, _ in cells) + 1
    width = max(column for _, column in cells) + 1
    if height * width > 40_000:
        raise ValueError("Use a grid with at most 40,000 cells.")
    grid = [[cells.get((row, column)) for column in range(width)] for row in range(height)]
    return {"width": width, "height": height, "valid_cells": len(valid),
            "missing_cells": height * width - len(valid), "ndvi": grid}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-uav-farm-health-index-map-analysis", lambda: main('Aligned red and near-infrared NDVI grid', summarize)))
