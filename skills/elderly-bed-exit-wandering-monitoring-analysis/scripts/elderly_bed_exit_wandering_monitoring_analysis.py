"""Associate the first logged room departure with a preceding known bed exit."""
from skills.video_review_runtime.scripts.measurements import bounded, main, one_of
from skills.video_review_runtime.scripts.time_records import ordered_records


def summarize(path):
    rows = ordered_records(path, {"elapsed_s": bounded(0, 1e8),
                                  "event": one_of("in_bed", "bed_exit", "room_exit")}, minimum=1)
    bed_time = None
    exits = 0
    associated = []
    for seconds, event in rows:
        if event == "in_bed":
            bed_time = None
        elif event == "bed_exit":
            exits += 1
            bed_time = seconds
        elif bed_time is not None:
            associated.append({"exit_elapsed_s": bed_time, "seconds_to_room_exit": round(seconds - bed_time, 3)})
            bed_time = None
    return {"bed_exits": exits, "bed_exits_followed_by_room_exit": len(associated),
            "matching_events": associated}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("elderly-bed-exit-wandering-monitoring-analysis", lambda: main('Bed exit and room passage log', summarize)))
