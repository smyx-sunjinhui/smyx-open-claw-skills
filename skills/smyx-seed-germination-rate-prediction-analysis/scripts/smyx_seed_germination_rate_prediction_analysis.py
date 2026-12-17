from skills.video_review_runtime.scripts.measurements import increasing, main, records


def summarize(path):
    rows = records(path, {"day": int, "total_seeds": int, "germinated_count": int})
    cohort = rows[0][1]
    if not cohort or any(total != cohort or germinated > total for _, total, germinated in rows):
        raise ValueError("Use a fixed positive cohort size and valid germinated counts.")
    if not increasing([day for day, _, _ in rows]):
        raise ValueError("List one observation per day in ascending order.")
    if any(left[2] > right[2] for left, right in zip(rows, rows[1:])):
        raise ValueError("Cumulative germination counts must stay the same or increase.")
    samples = [{"day": day, "germinated_count": count, "observed_percent": round(100 * count / cohort, 2)}
               for day, _, count in rows]
    return {"total_seeds": cohort, "observations": samples,
            "review_zh": "结果来自该批样本的累计计数。保留观测日期与未发芽数量，便于按试验条件复查。"}


if __name__ == "__main__":
    from skills.paid_cloud_runtime.scripts.review import run

    raise SystemExit(run("smyx-seed-germination-rate-prediction-analysis", lambda: main('Observed Seed Germination', summarize)))
