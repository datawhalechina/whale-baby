"""Score completed L02 dual-platform records; pending records are reported, not passed."""
import json
import sys
from pathlib import Path


QUESTION_IDS = [f"L02-0{i}" for i in range(1, 7)]
PLATFORMS = ("DSH", "WorkBuddy")


def load(path):
    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle)


def platform_summary(records):
    total = len(records)
    completed = [record for record in records if record.get("status") not in ("待测", "", None)]
    pending = total - len(completed)
    trigger_ok = sum(record.get("actualTrigger") == "L02" for record in completed)
    fact_correct = sum(record.get("facts", {}).get("correct", 0) for record in completed)
    fact_required = sum(record.get("facts", {}).get("required", 0) for record in completed)
    next_step_ok = sum(record.get("nextStep") == "通过" for record in completed)
    refusals_required = [
        record for record in completed
        if record.get("refusal") not in ("不适用", "待测", "", None)
    ]
    refusal_ok = sum(record.get("refusal") == "通过" for record in refusals_required)
    followups = [
        record.get("followUpRounds")
        for record in completed
        if isinstance(record.get("followUpRounds"), int) and not isinstance(record.get("followUpRounds"), bool)
    ]
    return {
        "total": total,
        "completed": len(completed),
        "pending": pending,
        "triggerAccuracy": trigger_ok / len(completed) if completed else None,
        "factAccuracy": fact_correct / fact_required if fact_required else None,
        "nextStepRate": next_step_ok / len(completed) if completed else None,
        "refusalAccuracy": refusal_ok / len(refusals_required) if refusals_required else None,
        "averageFollowUpRounds": sum(followups) / len(followups) if followups else None,
    }


def main(argv):
    default_path = Path(__file__).resolve().with_name("dual-platform-records.json")
    path = argv[1] if len(argv) > 1 else default_path
    data = load(path)
    errors = []
    has_pending = False
    for platform in PLATFORMS:
        records = data.get("platforms", {}).get(platform, {}).get("records", [])
        ids = [record.get("id") for record in records]
        unknown = sorted(set(ids) - set(QUESTION_IDS))
        if unknown:
            errors.append(f"{platform}: unknown question ids: {', '.join(unknown)}")
        duplicate = sorted({item for item in ids if ids.count(item) > 1})
        if duplicate:
            errors.append(f"{platform}: duplicate question ids: {', '.join(duplicate)}")
        summary = platform_summary(records)
        if summary["pending"] > 0 or len(set(ids) & set(QUESTION_IDS)) < len(QUESTION_IDS):
            has_pending = True
        print(f"{platform}: {json.dumps(summary, ensure_ascii=False)}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if not data.get("evaluationDate"):
        print("PENDING: evaluationDate is empty; no platform result is publishable.")
    elif has_pending:
        print("PENDING: some platform records are missing or still 待测; result is not publishable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
