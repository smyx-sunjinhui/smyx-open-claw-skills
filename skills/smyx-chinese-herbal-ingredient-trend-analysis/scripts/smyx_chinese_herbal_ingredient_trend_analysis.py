"""Compare repeated CIELAB color measurements from the same plant batch."""
from math import dist

from skills.video_review_runtime.scripts.measurements import bounded, main
from skills.video_review_runtime.scripts.time_records import ordered_records


def summarize(path):
    color = bounded(-128, 127)
    rows = ordered_records(path, {"elapsed_h": bounded(0, 1e6), "l_star": bounded(0, 100),
                                  "a_star": color, "b_star": color})
    beginning, *baseline = rows[0]
    series = [{
        "elapsed_h": time, "lightness_change": round(light - baseline[0], 3),
        "a_star_change": round(green_red - baseline[1], 3),
        "delta_e_cie76_against_first": round(dist(baseline, (light, green_red, blue_yellow)), 3),
    } for time, light, green_red, blue_yellow in rows[1:]]
    return {"observations": len(rows), "elapsed_hours": round(rows[-1][0] - beginning, 3),
            "series": series}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-chinese-herbal-ingredient-trend-analysis", lambda: main('Plant material instrumental color change', summarize)))
