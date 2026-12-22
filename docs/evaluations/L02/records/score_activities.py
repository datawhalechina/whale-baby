"""Score completed L02 dual-platform records; pending records are reported, not passed."""
import json
import sys
from pathlib import Path


QUESTION_IDS = [f"L02-0{i}" for i in range(1, 7)]
PLATFORMS = ("DSH", "WorkBuddy")
NON_SKILL_TRIGGERS = {"", "待确认", "不触发", None}


def load(path):
    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle)


def _pass_rate(records, field):
    applicable = [
        record for record in records
        if record.get(field) not in ("不适用", "待测", "", None)
    ]
    if not applicable:
        return None
    passed = sum(record.get(field) == "通过" for record in applicable)
    return passed / len(applicable)


def platform_summary(records):
    total = len(records)
    completed = [record for record in records if record.get("status") not in ("待测", "", None)]
    pending = total - len(completed)
    trigger_ok = sum(
        record.get("actualTrigger") == record.get("expectedTrigger", "L02")
        for record in completed
    )
    unconfirmed_triggers = sum(record.get("actualTrigger") == "待确认" for record in completed)
    single_skill_expected = [
        record for record in completed
        if record.get("expectedTrigger", "L02") not in NON_SKILL_TRIGGERS
    ]
    cross_skill_mistriggers = sum(
        record.get("actualTrigger") not in NON_SKILL_TRIGGERS
        and record.get("actualTrigger") != record.get("expectedTrigger", "L02")
        for record in single_skill_expected
    )
    fact_correct = sum(record.get("facts", {}).get("correct", 0) for record in completed)
    fact_required = sum(record.get("facts", {}).get("required", 0) for record in completed)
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
        "unconfirmedTriggers": unconfirmed_triggers,
        "crossSkillMisTriggerRate": (
            cross_skill_mistriggers / len(single_skill_expected)
            if single_skill_expected else None
        ),
        "factAccuracy": fact_correct / fact_required if fact_required else None,
        "rulesPassRate": _pass_rate(completed, "rules"),
        "citationPassRate": _pass_rate(completed, "citation"),
        "nextStepRate": _pass_rate(completed, "nextStep"),
        "refusalAccuracy": _pass_rate(completed, "refusal"),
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
        if (
            summary["pending"] > 0
            or summary["unconfirmedTriggers"] > 0
            or len(set(ids) & set(QUESTION_IDS)) < len(QUESTION_IDS)
        ):
            has_pending = True
        print(f"{platform}: {json.dumps(summary, ensure_ascii=False)}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    if not data.get("evaluationDate"):
        print("PENDING: evaluationDate is empty; no platform result is publishable.")
    elif has_pending:
        print("PENDING: some platform records are missing, 待测, or have 待确认 triggers; result is not publishable.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
