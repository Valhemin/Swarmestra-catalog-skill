"""Match a local candidate and reviewed results against a separately approved release plan."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys


def digest(path, label):
    if path.is_symlink() or not path.is_file() or path.stat().st_size == 0:
        raise ValueError(f"{label} must be a nonempty regular file")
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def unique_fields(pairs):
    # Default JSON decoding would silently replace an earlier required check.
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("duplicate JSON field")
        fields[key] = value
    return fields


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def report_path(directory, name):
    if not nonblank(name) or any(part in name for part in ("/", "\\", ":")) or name in (".", ".."):
        raise ValueError("evidence must be a filename beside the results")
    return directory / name


def utc_time(data, field):
    try:
        return datetime.strptime(data.get(field), "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    except (TypeError, ValueError):
        raise ValueError(f"invalid {field}, expected UTC YYYY-MM-DDTHH:MM:SSZ") from None


def production_window(plan, manifest_path):
    if digest(manifest_path, "manifest") != plan["manifest_sha256"]:
        raise ValueError("target manifest differs from the plan")
    manifest = read_json(manifest_path)
    if not isinstance(manifest, dict) or any(
        not nonblank(manifest.get(key)) for key in ("target", "revision", "config", "schema")
    ):
        raise ValueError("manifest needs target, revision, config and schema identities")

    areas = {"journey", "delivery", "security", "operations", "recovery"}
    for name in plan["required"]:
        area, _, detail = name.partition(":")
        if detail.strip():
            areas.discard(area)
    if areas:
        raise ValueError("missing production checks for " + ", ".join(sorted(areas)))

    start = utc_time(plan, "valid_from")
    now = datetime.now(timezone.utc)
    if not start <= now < utc_time(plan, "expires_at"):
        raise ValueError("outside the release evidence window")
    return start, now


def check(artifact, plan_path, results_path, manifest_path=None):
    plan = read_json(plan_path)
    plan_fields = {"run", "artifact_sha256", "required"}
    if manifest_path:
        plan_fields.update({"manifest_sha256", "valid_from", "expires_at"})
    if not isinstance(plan, dict) or set(plan) != plan_fields:
        raise ValueError("invalid plan fields, expected " + ", ".join(sorted(plan_fields)))
    if not nonblank(plan["run"]):
        raise ValueError("missing run identity")
    required = plan["required"]
    if not isinstance(required, dict) or not required:
        raise ValueError("expected a nonempty required map")
    if any(not nonblank(name) or not nonblank(env) for name, env in required.items()):
        raise ValueError("each required check needs a name and environment")
    if digest(artifact, "artifact") != plan["artifact_sha256"]:
        raise ValueError("artifact digest differs from the plan")

    rows = read_json(results_path)
    if not isinstance(rows, list):
        raise ValueError("expected a results array")
    fields = {"check", "environment", "run", "artifact_sha256", "attempts", "evidence", "evidence_sha256"}
    inputs = [artifact, plan_path, results_path]
    if manifest_path:
        inputs.append(manifest_path)
        start, now = production_window(plan, manifest_path)
        fields.update({"manifest_sha256", "observed_at"})
    seen = set()
    for number, row in enumerate(rows, 1):
        if not isinstance(row, dict) or not nonblank(row.get("check")):
            raise ValueError(f"row {number}: missing check name")
        if set(row) != fields:
            raise ValueError(f"row {number}: invalid result fields")
        name = row["check"]
        if name not in required:
            raise ValueError(f"row {number}: unplanned check")
        if name in seen:
            raise ValueError(f"row {number}: duplicate check")
        seen.add(name)
        for field in ("run", "artifact_sha256"):
            if row.get(field) != plan[field]:
                raise ValueError(f"row {number}: mismatched {field}")
        if manifest_path:
            if row["manifest_sha256"] != plan["manifest_sha256"]:
                raise ValueError(f"row {number}: mismatched manifest_sha256")
            if not start <= utc_time(row, "observed_at") <= now:
                raise ValueError(f"row {number}: observed_at is stale or in the future")
        if row.get("environment") != required[name]:
            raise ValueError(f"row {number}: mismatched environment")
        if row.get("attempts") != ["pass"]:
            raise ValueError(f"row {number}: review failed, missing or repeated attempts")
        report = report_path(results_path.parent, row.get("evidence"))
        if not report.is_file() or any(report.samefile(path) for path in inputs):
            raise ValueError(f"row {number}: expected an independent evidence file")
        if digest(report, "evidence") != row.get("evidence_sha256"):
            raise ValueError(f"row {number}: changed evidence")
    missing = required.keys() - seen
    if missing:
        raise ValueError(f"{len(missing)} required checks missing")
    return len(seen)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--production", type=Path, metavar="MANIFEST",
                        help="check target identity, release window and production coverage")
    parser.add_argument("artifact", type=Path)
    parser.add_argument("plan", type=Path)
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        count = check(args.artifact, args.plan, args.results, args.production)
    except (OSError, ValueError, RecursionError) as error:
        print(f"HOLD: {error}", file=sys.stderr)
        return 1
    print(f"{count} required checks matched. Review evidence and release policy before deciding.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
