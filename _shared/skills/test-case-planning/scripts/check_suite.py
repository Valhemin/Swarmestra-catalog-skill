"""Check a reviewed inventory against fresh Playwright JSON and JUnit XML reports."""
import argparse
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("duplicate JSON field")
        fields[key] = value
    return fields


def required_cases(path):
    rows = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty list of required cases")
    required = set()
    for row in rows:
        if not isinstance(row, list) or len(row) < 3 or not all(isinstance(s, str) for s in row):
            raise ValueError("invalid required case")
        if row[0] not in ("playwright", "junit") or not row[-1].strip():
            raise ValueError("expected runner and title in required case")
        if tuple(row) in required:
            raise ValueError(f"duplicate required case: {row!r}")
        required.add(tuple(row))
    return required


def junit_cases(path):
    source = path.read_text(encoding="utf-8-sig")
    if "<!DOCTYPE" in source or "<!ENTITY" in source or "\x00" in source:
        raise ValueError("expected UTF-8 JUnit without DTD or entities")
    root = ET.fromstring(source)
    if root.tag not in ("testsuites", "testsuite"):
        raise ValueError("unsupported JUnit root")
    for suite in root.iter():
        if suite.tag in ("testsuites", "testsuite"):
            if suite.get("status", "passed") not in ("passed", "pass", "run", "success"):
                raise ValueError("check JUnit suite status")
            for child in suite:
                if child.tag not in ("testsuite", "testcase", "properties", "system-out", "system-err"):
                    raise ValueError(f"review JUnit suite element: {child.tag}")
            if "tests" in suite.attrib and int(suite.get("tests")) != sum(1 for _ in suite.iter("testcase")):
                raise ValueError("JUnit count mismatch")
            for key in ("errors", "failures", "skipped", "disabled"):
                if int(suite.get(key, "0")) != 0:
                    raise ValueError(f"JUnit suite reports {key}")
        elif suite.tag == "testcase":
            name = suite.get("name", "")
            identity = ("junit", suite.get("classname", ""), name)
            if not name.strip():
                raise ValueError("unnamed JUnit case")
            for flag in ("disabled", "skipped", "failed", "flaky"):
                if suite.get(flag, "false").lower() not in ("false", "0"):
                    raise ValueError(f"review JUnit {flag}: {identity!r}")
            if suite.get("status", "passed") not in ("passed", "pass", "run", "success"):
                raise ValueError(f"check JUnit status: {identity!r}")
            if suite.get("result", "completed") not in ("completed", "passed", "success"):
                raise ValueError(f"check JUnit result: {identity!r}")
            for child in suite:
                if child.tag not in ("properties", "system-out", "system-err"):
                    raise ValueError(f"review {child.tag} in {identity!r}")
            yield identity


def playwright_suite(suite, parents=()):
    titles = parents + (suite["title"],)
    for spec in suite.get("specs", []):
        if not spec["tests"]:
            raise ValueError("empty Playwright spec")
        for test in spec["tests"]:
            identity = ("playwright", test["projectName"], *titles, spec["title"])
            if not all(isinstance(part, str) for part in identity) or not spec["title"].strip():
                raise ValueError("invalid Playwright case title")
            attempts = test["results"]
            if spec["ok"] is not True or test["expectedStatus"] != "passed" or test["status"] != "expected":
                raise ValueError(f"check Playwright outcome: {identity!r}")
            if len(attempts) != 1:
                raise ValueError(f"missing or repeated attempts: {identity!r}")
            result = attempts[0]
            if type(result["retry"]) is not int or result["retry"] != 0:
                raise ValueError(f"check Playwright attempt index: {identity!r}")
            if result["status"] != "passed" or result.get("errors", []) != [] or result.get("error"):
                raise ValueError(f"check Playwright attempt: {identity!r}")
            yield identity
    for child in suite.get("suites", []):
        yield from playwright_suite(child, titles)


def playwright_cases(path):
    report = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    if report["errors"] != []:
        raise ValueError("Playwright runner errors")
    stats = report["stats"]
    for key in ("expected", "unexpected", "flaky", "skipped"):
        if type(stats[key]) is not int or stats[key] < 0:
            raise ValueError(f"invalid Playwright count: {key}")
    if any(stats[key] != 0 for key in ("unexpected", "flaky", "skipped")):
        raise ValueError("Playwright reported unexpected, flaky or skipped tests")
    count = 0
    for suite in report["suites"]:
        for identity in playwright_suite(suite):
            count += 1
            yield identity
    if count != stats["expected"]:
        raise ValueError("Playwright count mismatch")


def compare(plan, reports):
    required = required_cases(plan)
    observed = set()
    readers = {".xml": junit_cases, ".json": playwright_cases}
    for path in reports:
        reader = readers.get(path.suffix.lower())
        if not reader:
            raise ValueError("expected .xml or .json report")
        before = len(observed)
        for identity in reader(path):
            if identity in observed:
                raise ValueError(f"duplicate reported case: {identity!r}")
            observed.add(identity)
        if before == len(observed):
            raise ValueError(f"empty report: {path.name}")
    missing = required - observed
    if missing:
        raise ValueError(f"{len(missing)} missing required cases, first: {min(missing)!r}")
    print(f"{len(required)} required cases covered, {len(observed)} unique passes observed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("reports", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        compare(args.plan, args.reports)
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError, RecursionError, ET.ParseError) as error:
        print(f"Check suite: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
