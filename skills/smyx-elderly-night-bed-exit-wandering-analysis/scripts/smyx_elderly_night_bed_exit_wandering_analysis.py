"""List bed-exit intervals annotated within the selected overnight record."""
from skills.video_review_runtime.scripts.measurements import main
from skills.video_review_runtime.scripts.time_records import state_totals, status_windows

STATES = ("in_bed", "out_of_bed", "unobserved")


def summarize(path):
    rows = status_windows(path, STATES)
    episodes = []
    prior = None
    for start, end, state in rows:
        if state == "out_of_bed":
            if prior and prior[2] == state and prior[1] == start:
                episodes[-1]["end_s"] = end
            else:
                episodes.append({"start_s": start, "end_s": end,
                                 "departure_observed": bool(prior and prior[1] == start and prior[2] == "in_bed")})
        prior = (start, end, state)
    return {**state_totals(rows, STATES), "bed_exit_episodes": episodes,
            "observed_departures": sum(item["departure_observed"] for item in episodes)}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-elderly-night-bed-exit-wandering-analysis", lambda: main('Reviewed nighttime bed-exit intervals', summarize)))
