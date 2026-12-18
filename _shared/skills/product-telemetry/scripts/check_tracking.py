"""Compare isolated event captures with an independent plan without logging payloads."""
import argparse
import json
from pathlib import Path
import sys


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("duplicate JSON field")
        fields[key] = value
    return fields


def nonblank(value):
    return isinstance(value, str) and bool(value.strip())


def read_input(path, *, capture):
    data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    if not isinstance(data, dict):
        raise ValueError("expected an object")
    if capture and data.pop("complete", None) is not True:
        raise ValueError("capture must be complete")
    if set(data) != {"run", "build", "environment", "cases"}:
        raise ValueError("expected run, build, environment and cases")
    for key in ("run", "build", "environment"):
        if not nonblank(data[key]):
            raise ValueError(f"missing {key}")
    cases = data["cases"]
    if not isinstance(cases, dict) or not cases:
        raise ValueError("missing cases")
    for case, events in cases.items():
        if not nonblank(case) or not isinstance(events, list):
            raise ValueError("invalid case or events")
        for event in events:
            if not isinstance(event, dict) or set(event) != {"destination", "name", "properties"}:
                raise ValueError("invalid events schema")
            if not nonblank(event["destination"]) or not nonblank(event["name"]):
                raise ValueError("missing destination or event name")
            if not isinstance(event["properties"], dict):
                raise ValueError("expected event properties object")
    return data


def check(plan_path, capture_path):
    plan = read_input(plan_path, capture=False)
    observed = read_input(capture_path, capture=True)
    for key in ("run", "build", "environment"):
        if plan[key] != observed[key]:
            raise ValueError(f"mismatched {key}")
    expected = plan["cases"]
    if not any(expected.values()):
        raise ValueError("include a positive control")
    if expected.keys() != observed["cases"].keys():
        raise ValueError("missing or unexpected cases")
    for index, (case, events) in enumerate(expected.items(), start=1):
        # Python equality would allow true to replace 1, including in nested objects.
        actual = json.dumps(observed["cases"][case], sort_keys=True, allow_nan=False)
        if json.dumps(events, sort_keys=True, allow_nan=False) != actual:
            raise ValueError(f"events differ in plan case {index}")
    return len(expected)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("capture", type=Path)
    args = parser.parse_args()
    try:
        count = check(args.plan, args.capture)
    except (OSError, UnicodeError, RecursionError, json.JSONDecodeError):
        print("Tracking check failed: unreadable input", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"Tracking check failed: {error}", file=sys.stderr)
        return 1
    print(f"{count} cases matched the event plan at the captured boundary.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
