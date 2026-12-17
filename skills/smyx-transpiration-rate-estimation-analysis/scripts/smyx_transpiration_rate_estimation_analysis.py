from skills.video_review_runtime.scripts.measurements import increasing, main, records


def summarize(path):
    rows = records(path, {"elapsed_hours": float, "plant_system_g": float, "control_system_g": float})
    if len(rows) < 2 or not increasing([hour for hour, _, _ in rows]):
        raise ValueError("Enter at least two readings with strictly increasing elapsed hours.")
    intervals = []
    for start, stop in zip(rows, rows[1:]):
        elapsed = stop[0] - start[0]
        if elapsed < 1 / 3600:
            raise ValueError("Record weighing times at least one second apart.")
        difference = (start[1] - stop[1]) - (start[2] - stop[2])
        intervals.append({"start_hours": start[0], "end_hours": stop[0],
                          "control_adjusted_loss_g": round(difference, 3),
                          "rate_g_per_hour": round(difference / elapsed, 3)})
    return {"intervals": intervals,
            "review_zh": "用同期空白对照扣除非植株失水。称量之间如有浇水、倾洒或挪动，请重新核对该时段。"}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-transpiration-rate-estimation-analysis", lambda: main('Control-Adjusted Plant Water-Loss Rate', summarize)))
