"""Check routing and reviewed results from one model and catalog revision."""
import argparse
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("duplicate JSON field")
        fields[key] = value
    return fields


def load_cases(skill):
    path = ROOT / "tests/skill-cases.jsonl"
    cases = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line, object_pairs_hook=unique_fields)
        if skill and row["skill"] != skill:
            continue
        for field in ("prompt", "near_miss"):
            key = (row["skill"], row["role"], row[field])
            if key in cases:
                raise ValueError(f"duplicate case: {key}")
            cases[key] = field == "prompt"
    if not cases:
        raise ValueError(f"no cases for {skill}")
    return cases


def check_row(row, results, cases, trials):
    if not isinstance(row, dict):
        raise ValueError("expected an object")
    for field in ("model", "revision", "skill", "role", "prompt", "grade", "evidence"):
        if not isinstance(row.get(field), str) or not row[field].strip():
            raise ValueError(f"missing {field}")
    key = (row["skill"], row["role"], row["prompt"])
    if key not in cases:
        raise ValueError("unknown skill, role or prompt")
    trial = row.get("trial")
    if type(trial) is not int or not 1 <= trial <= trials:
        raise ValueError("trial outside requested range")
    loaded = row.get("loaded")
    if not isinstance(loaded, list) or not all(isinstance(item, str) and item.strip() for item in loaded):
        raise ValueError("loaded must be a list of skill IDs")
    if row["grade"] not in ("pass", "fail", "blocked"):
        raise ValueError("expected pass, fail or blocked")
    directory = results.parent
    relative_path = Path(row["evidence"])
    if relative_path.is_absolute():
        raise ValueError("expected a relative evidence path")
    evidence = (directory / relative_path).resolve()
    if directory not in evidence.parents or not evidence.is_file():
        raise ValueError("expected an evidence file in the results directory")
    if evidence.samefile(results):
        raise ValueError("results require separate evidence")
    # Alternate names and hard links still refer to the same trial artifact.
    info = evidence.stat()
    if not info.st_size:
        raise ValueError("empty evidence file")
    return key, trial, (info.st_dev, info.st_ino)


def evaluate(path, skill, trials):
    cases = load_cases(skill)
    seen = set()
    evidence_files = set()
    counts = Counter()
    run = None
    with path.open(encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            try:
                row = json.loads(line, object_pairs_hook=unique_fields)
                key, trial, file_id = check_row(row, path, cases, trials)
                identity = (row["model"], row["revision"])
                if run and run != identity:
                    raise ValueError("model or revision changed within one run")
                run = identity
                if (key, trial) in seen:
                    raise ValueError("duplicate trial")
                if file_id in evidence_files:
                    raise ValueError("reused evidence file across trials")
                seen.add((key, trial))
                evidence_files.add(file_id)
            except (ValueError, OSError) as error:
                raise ValueError(f"line {number}: {error}") from error

            if row["grade"] == "blocked":
                counts["blocked"] += 1
                continue
            activated = row["skill"] in row["loaded"]
            if activated != cases[key]:
                counts["missed" if cases[key] else "false_activations"] += 1
            if row["grade"] == "fail":
                counts["failed"] += 1
            elif activated == cases[key]:
                counts["passed"] += 1

    expected = len(cases) * trials
    counts["missing"] = expected - len(seen)
    fields = ("passed", "failed", "blocked", "missing", "missed", "false_activations")
    print(" ".join(f"{field}={counts[field]}" for field in fields))
    return counts["passed"] == expected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--skill", help="check a file for just this skill")
    parser.add_argument("--trials", type=int, default=1, help="expected trials per prompt")
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("--trials must be positive")
    try:
        if not evaluate(args.results.resolve(), args.skill, args.trials):
            raise SystemExit(1)
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
