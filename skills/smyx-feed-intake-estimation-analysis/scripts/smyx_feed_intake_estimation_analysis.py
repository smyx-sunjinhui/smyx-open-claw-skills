from skills.video_review_runtime.scripts.measurements import main, records


def summarize(path):
    rows = records(path, {"offered_g": float, "remaining_g": float, "spilled_g": float})
    if any(remaining + spilled > offered + 1e-9 for offered, remaining, spilled in rows):
        raise ValueError("Remaining and spilled feed cannot exceed the offered amount.")
    estimates = [round(max(0, offered - remaining - spilled), 3) for offered, remaining, spilled in rows]
    return {"estimated_consumed_g": estimates, "total_estimated_consumed_g": round(sum(estimates), 3),
            "review_zh": "重量使用克。按每条记录扣除剩料和可称量的洒落。多只动物共槽时仅反映该采食槽总量。"}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-feed-intake-estimation-analysis", lambda: main('Measured Feed Intake Estimate', summarize)))
