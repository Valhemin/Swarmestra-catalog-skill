"""Exercise the same isolated CLI commands authors and CI run."""
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CatalogTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        # Include the real rubric routes and marketplace in each small fixture.
        for directory in ("scripts", "_rules", "_shared", "ai-engineer", "debugger"):
            shutil.copytree(ROOT / directory, self.root / directory)
        shutil.copy(ROOT / "marketplace.json", self.root)
        self.skill = self.root / "ai-engineer/skills/forecast/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text('---\nname: forecast\ndescription: "Forecast demand: weekly"\n---\nUse sales data.\n')
        self.index = self.root / "index.json"
        self.cli("index")

    def cli(self, script, *, fails=False):
        result = subprocess.run(
            [sys.executable, "-I", f"scripts/{script}.py"], cwd=self.root,
            capture_output=True, text=True, timeout=15,
        )
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 1 if fails else 0, output)
        return output

    def test_export_rejects_stale_catalog_and_cleans_up_after_copy_failure(self):
        with tempfile.TemporaryDirectory() as parent:
            destination = Path(parent) / "project"
            cmd = [sys.executable, "-I", "scripts/export.py", "codex", "ai-engineer", str(destination)]
            self.skill.write_text(self.skill.read_text().replace("Forecast demand", "Predict demand"))
            stale = subprocess.run(cmd, cwd=self.root, capture_output=True, text=True, timeout=15)
            self.assertEqual(stale.returncode, 2)
            self.assertIn("stale index.json", stale.stderr)
            self.assertFalse(destination.exists())

            self.cli("index")
            shutil.copy(ROOT / "LICENSE", self.root)
            missing = subprocess.run(cmd, cwd=self.root, capture_output=True, text=True, timeout=15)
            self.assertEqual(missing.returncode, 2)
            self.assertIn("SOURCES.md", missing.stderr)
            self.assertFalse(destination.exists())

            shutil.copy(ROOT / "SOURCES.md", self.root)
            subprocess.run(cmd, cwd=self.root, capture_output=True, check=True, timeout=15)
            guide = destination / ".agents/skills/forecast/SKILL.md"
            self.assertIn("Predict demand", guide.read_text())

    def test_discover_local_and_shared_from_index(self):
        self.cli("check")
        data = json.loads(self.index.read_text())
        roles = {role["id"]: role["skills"] for role in data["roles"]}
        self.assertEqual(data["format"], 1)
        self.assertIn("forecast", roles["ai-engineer"])
        self.assertNotIn("forecast", data["shared"])
        self.assertNotIn("forecast", roles["debugger"])
        self.assertEqual(data["skills"]["forecast"], "Forecast demand: weekly")
        self.assertIn("context-engineering", data["shared"])
        self.assertEqual(roles["debugger"].count("systematic-debugging"), 1)
        for names in roles.values():
            for name in names:
                self.assertTrue(data["skills"][name].strip())

    def test_role_discovery_matches_the_installed_metadata(self):
        data = json.loads(self.index.read_text())
        role = next(r for r in data["roles"] if r["id"] == "ai-engineer")
        src = (self.root / "ai-engineer/ROLE.md").read_text()
        for key in ("name", "description", "model-tier", "domain"):
            self.assertIn(f"{key}: {role[key]}\n", src)
        changed = src.replace(role["description"], "Evaluate retrieval with representative queries.")
        (self.root / "ai-engineer/ROLE.md").write_text(changed)
        self.assertIn("stale", self.cli("check", fails=True))

    def test_refuse_ambiguous_roles_rules_and_invalid_tiers(self):
        role = self.root / "debugger/ROLE.md"
        rule = self.root / "_rules/test-strategy.md"
        for path, key, value, reason in (
            (role, "name", "AI   engineer", "duplicate display name"),
            (rule, "name", "security BASICS", "duplicate display name"),
            (role, "model-tier", "maximal", "model-tier"),
        ):
            with self.subTest(path=path, key=key):
                source = path.read_text()
                path.write_text(re.sub(f"^{key}: .*", f"{key}: {value}", source, flags=re.M))
                try:
                    self.assertIn(reason, self.cli("index", fails=True))
                finally:
                    path.write_text(source)

    def test_read_only_check_and_idempotent_regeneration(self):
        before = self.index.read_bytes()
        self.skill.write_text(self.skill.read_text().replace("weekly", "monthly"))
        self.assertIn("stale", self.cli("check", fails=True))
        self.assertEqual(self.index.read_bytes(), before)
        self.cli("index")
        self.cli("check")
        after = self.index.read_bytes()
        self.assertNotEqual(before, after)
        self.cli("index")
        self.assertEqual(self.index.read_bytes(), after)

    def test_bad_skill_cannot_replace_good_index(self):
        before = self.index.read_bytes()
        for header in ("name: other\ndescription: test", "name: forecast\ndescription: ",
                       "name: forecast\ndescription: test: now",
                       "name: forecast\nname: forecast\ndescription: test",
                       "name: forecast\ndescription: " + "x" * 1025):
            with self.subTest(header=header[:50]):
                self.skill.write_text(f"---\n{header}\n---\nBody\n")
                self.assertIn("forecast", self.cli("index", fails=True))
                self.assertEqual(self.index.read_bytes(), before)

    def test_reject_collision_before_install(self):
        duplicate = self.skill.parent.with_name("context-engineering")
        shutil.copytree(self.root / "_shared/skills/context-engineering", duplicate)
        self.assertIn("context-engineering", self.cli("check", fails=True))

    def test_missing_local_skill_file(self):
        self.skill.unlink()
        self.assertIn("forecast", self.cli("check", fails=True))

    def test_link_must_be_installed_with_skill(self):
        self.skill.write_text(self.skill.read_text() + "[guide](references/week.md#sales)\n")
        self.assertIn("week.md", self.cli("check", fails=True))
        guide = self.skill.parent / "references/week.md"
        guide.parent.mkdir()
        guide.write_text("# Sales\n")
        self.cli("check")
        self.skill.write_text(self.skill.read_text() + "[outside](../../../ROLE.md)\n")
        self.assertIn("ROLE.md", self.cli("check", fails=True))

    def test_invalid_rule_trigger(self):
        rule = self.root / "_rules/example.md"
        rule.write_text("---\nname: Example\ncategory: UI\ndefault: off\ndescription: Demo\n---\nTest\n")
        self.assertIn("when", self.cli("check", fails=True))

    def test_hidden_symlink_fails_before_index_write(self):
        before = self.index.read_bytes()
        folder = self.root / ".github"
        folder.mkdir()
        (folder / "link").symlink_to(self.skill)
        self.assertIn("symlink", self.cli("check", fails=True))
        self.assertEqual(self.index.read_bytes(), before)

    def test_marketplace_rejects_ambiguous_names_and_missing_strings(self):
        feed = self.root / "marketplace.json"
        pack = {"name": "example", "repo": "author/pack", "when": "checking product pages"}
        for other in (dict(pack, repo="author/other"), dict(pack, name="other", when=None)):
            with self.subTest(pack=other):
                feed.write_text(json.dumps({"packs": [pack, other]}))
                self.assertIn("marketplace", self.cli("check", fails=True))

    def test_missing_rules_fail_before_regeneration(self):
        before = self.index.read_bytes()
        shutil.rmtree(self.root / "_rules")
        self.assertIn("_rules", self.cli("index", fails=True))
        self.assertEqual(self.index.read_bytes(), before)

    def test_invalid_nested_document_link(self):
        guide = self.skill.parent / "references/guide.md"
        guide.parent.mkdir()
        self.skill.write_text(self.skill.read_text() + "[guide](references/guide.md)\n")
        guide.write_text("[Broken](missing.csv)\n")
        self.assertIn("missing.csv", self.cli("check", fails=True))
        guide.with_name("missing.csv").write_text("date,amount\n")
        self.cli("check")

    def test_reject_multiline_routing_metadata(self):
        self.skill.write_text("---\nname: forecast\ndescription: example\n  continuation\n---\nTest\n")
        self.assertIn("forecast", self.cli("index", fails=True))


class ProductionCatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))
        cls.roles = {role["id"]: role["skills"] for role in cls.index["roles"]}
        lines = (ROOT / "tests/skill-cases.jsonl").read_text(encoding="utf-8").splitlines()
        cls.cases = [json.loads(line) for line in lines]

    def test_each_skill_has_a_distinct_case_in_an_installed_role(self):
        skills = self.index["skills"]
        self.assertCountEqual([case["skill"] for case in self.cases], skills.keys())
        prompts = set()
        for case in self.cases:
            with self.subTest(skill=case["skill"]):
                self.assertIn(case["skill"], self.roles[case["role"]])
                for field in ("prompt", "near_miss", "expected"):
                    self.assertIsInstance(case[field], str)
                    self.assertTrue(case[field].strip())
                positive = case["prompt"].strip().casefold()
                self.assertNotIn(positive, prompts)
                prompts.add(positive)
                self.assertNotEqual(positive, case["near_miss"].strip().casefold())
                self.assertNotIn(case["expected"], (case["prompt"], case["near_miss"]))

    def test_every_installation_resolves_the_indexed_description(self):
        shared = set(self.index["shared"])
        self.assertSetEqual(shared, {p.name for p in (ROOT / "_shared/skills").iterdir() if p.is_dir()})
        self.assertSetEqual(set(self.roles), {p.parent.name for p in ROOT.glob("*/ROLE.md")})
        mounted = set()
        for role, names in self.roles.items():
            self.assertEqual(len(names), len(set(names)), role)
            for name in names:
                with self.subTest(role=role, skill=name):
                    folder = "_shared" if name in shared else role
                    path = ROOT / folder / "skills" / name / "SKILL.md"
                    header = path.read_text(encoding="utf-8").split("\n---\n", 1)[0]
                    description = next(line for line in header.splitlines() if line.startswith("description:"))
                    value = description.partition(":")[2].strip().strip("\"'")
                    self.assertEqual(value, self.index["skills"][name])
                    mounted.add(name)
        self.assertSetEqual(mounted, set(self.index["skills"]))

    def test_explicit_only_policy_for_architecture_review(self):
        folder = ROOT / "architect-reviewer/skills/improve-codebase-architecture"
        header = (folder / "SKILL.md").read_text().split("\n---\n", 1)[0]
        self.assertIn("disable-model-invocation: true", header.splitlines())
        policy = (folder / "agents/openai.yaml").read_text()
        self.assertRegex(policy, r"(?m)^policy:\n  allow_implicit_invocation: false$")

    def test_submission_tracker_round_trip(self):
        path = ROOT / "link-builder/skills/directory-submissions/references/submission-tracker-template.csv"
        with path.open(newline="", encoding="utf-8") as template:
            header = next(csv.reader(template))
        self.assertEqual(len(header), len(set(header)))
        row = {"directory": "Example, Inc.", "url": "https://example.org/list",
               "approval": "pending", "status": "prepared", "listing_url": "",
               "link_target": "", "rel": "", "verified_date": "", "moderator_notes": "pending review"}
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "tracker.csv"
            with output.open("w", newline="", encoding="utf-8") as stream:
                writer = csv.DictWriter(stream, fieldnames=header)
                writer.writeheader()
                writer.writerow(row)
            with output.open(newline="", encoding="utf-8") as stream:
                record = next(csv.DictReader(stream))
                self.assertEqual({key: record[key] for key in row}, row)

    def test_reference_self_test_preserves_existing_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "anti-slop"
            shutil.copytree(ROOT / "_shared/skills/anti-slop", copy)
            cache = copy / "cache"
            cache.mkdir(exist_ok=True)
            marker = cache / "existing.md"
            marker.write_text("previously downloaded")
            result = subprocess.run(["node", "ref.mjs", "--self-test"], cwd=copy,
                                    capture_output=True, text=True, timeout=15)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertTrue(marker.is_file(), "the self-test removed the user's cache")
            self.assertEqual(marker.read_text(), "previously downloaded")

    def test_experiment_plan_example_is_reproducible(self):
        skill = ROOT / "_shared/skills/ab-testing"
        guide = (skill / "references/sample-size-guide.md").read_text(encoding="utf-8")
        example = guide.split("```python\n", 1)[1].split("```", 1)[0]
        result = subprocess.run([sys.executable, "-I", "-c", example], text=True, capture_output=True, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), "8158")
        self.assertIn("8,158 units per arm", guide)
        self.assertIn("16,316 total", guide)
        self.assertIn("references/sample-size-guide.md", (skill / "SKILL.md").read_text(encoding="utf-8"))

    def test_engineering_workflows_reach_the_roles_that_apply_them(self):
        developers = {"frontend-developer", "backend-developer", "fullstack-developer", "mobile-developer"}
        workflows = {
            "ab-testing": {"ab-test-analyst", "marketing-analyst", "ads-specialist", "email-marketer",
                           "product-marketer", "growth-marketer", "cro-specialist"},
            "schema": {"seo-structure-architect", "seo-specialist"},
            "product-telemetry": developers | {"marketing-analyst", "product-manager", "qa-expert",
                                                 "test-automator", "sre-engineer", "devops-engineer",
                                                 "release-manager", "ai-engineer", "data-engineer"},
            "secure-implementation": developers | {"api-designer", "architect-reviewer", "security-engineer",
                                                   "devops-engineer", "code-reviewer", "test-automator"},
            "test-case-planning": developers | {"qa-expert", "test-automator", "api-designer", "devops-engineer",
                                                "security-engineer", "code-reviewer", "ai-engineer", "data-engineer",
                                                "automation-engineer"},
            "release-readiness": {"release-manager", "qa-expert", "devops-engineer"},
            "production-readiness": developers | {"release-manager", "devops-engineer", "sre-engineer"},
            "project-foundation": developers | {"architect-reviewer", "dx-engineer", "ai-engineer"},
            "codebase-design": developers | {"architect-reviewer", "refactoring-specialist",
                                             "debugger", "code-reviewer", "design-system-engineer", "api-designer"},
            "systematic-debugging": developers | {"debugger"},
            "app-hardening": developers | {"security-engineer", "security-auditor", "release-manager",
                                           "devops-engineer", "code-reviewer"},
            "context-engineering": developers | {"architect-reviewer", "technical-writer"},
        }
        for skill, roles in workflows.items():
            with self.subTest(skill=skill):
                self.assertIn(skill, self.index["shared"])
                self.assertEqual(roles - {r for r, skills in self.roles.items() if skill in skills}, set())
        defaults = {r["id"] for r in self.index["rules"] if r["default"] == "on"}
        self.assertTrue({"modular-design", "app-integrity", "security-basics"} <= defaults)
        self.assertTrue({"project-start", "implementation-quality"} <= defaults)
        self.assertTrue({"test-strategy", "production-readiness"} <= defaults)
        self.assertIn("product-telemetry", defaults)

    def test_idea_to_delivery_requires_no_role_switch(self):
        planning = {"product-manager", "product-designer", "project-manager"}
        builders = {"fullstack-developer", "frontend-developer", "mobile-developer",
                    "backend-developer", "ai-engineer"}
        delivery = {"project-foundation", "spec-driven-dev", "codebase-design", "secure-implementation",
                    "systematic-debugging", "test-case-planning", "production-readiness", "release-readiness"}
        for role in planning | builders:
            with self.subTest(role=role):
                installed = set(self.roles[role])
                self.assertIn("idea-to-app", installed)
                if role in builders:
                    self.assertFalse(delivery - installed, delivery - installed)
        for role in ("qa-expert", "release-manager"):
            self.assertTrue({"test-case-planning", "production-readiness", "release-readiness"}
                            <= set(self.roles[role]), role)

    def test_named_skills_in_role_prompts_are_installed(self):
        for role, installed in self.roles.items():
            with self.subTest(role=role):
                text = (ROOT / role / "ROLE.md").read_text(encoding="utf-8")
                body = text.split("---", 2)[2]
                names = set(re.findall(r"`([a-z0-9-]+)`", body))
                references = names.intersection(self.index["skills"])
                self.assertFalse(references.difference(installed), references.difference(installed))

    def test_agent_routes_and_bilingual_entry_points(self):
        def links(name):
            body = (ROOT / name).read_text(encoding="utf-8")
            return set(re.findall(r"\]\(([^)\s]+)\)", body))

        routes = links("AGENTS.md")
        self.assertIn("index.json", routes)
        for entry in (routes, links("README.md"), links("README.vi.md")):
            self.assertIn("scripts/export.py", entry)
            self.assertIn("_shared/skills/idea-to-app/SKILL.md", entry)
            self.assertIn("_shared/skills/idea-to-app/references/booking.md", entry)
            self.assertIn("_shared/skills/idea-to-app/references/product-validation.md", entry)
            self.assertIn("_shared/skills/product-telemetry/SKILL.md", entry)
            self.assertIn("_shared/skills/product-telemetry/references/verification.md", entry)
            self.assertIn("_shared/skills/product-telemetry/references/operations.md", entry)
            self.assertIn("_shared/skills/production-readiness/references/deployment.md", entry)
        for link in routes:
            self.assertTrue((ROOT / link).exists(), link)
        self.assertIn("AGENTS.md", links("README.md"))
        commands = []
        for name in ("README.md", "README.vi.md"):
            body = (ROOT / name).read_text(encoding="utf-8")
            commands.append(re.findall(r"(?:python3 -I |node )[^\n`]+", body))
        self.assertEqual(*commands)
        self.assertEqual(links("README.md") - {"README.vi.md"}, links("README.vi.md") - {"README.md"})

    def test_readme_links_resolve(self):
        for current, alternate in (("README.md", "README.vi.md"), ("README.vi.md", "README.md")):
            with self.subTest(readme=current):
                readme = (ROOT / current).read_text(encoding="utf-8")
                links = re.findall(r"\]\(([^)\s]+)\)", readme)
                self.assertIn(alternate, links)
                for link in links:
                    if not link.startswith(("https://", "#")):
                        self.assertTrue((ROOT / link.partition("#")[0]).exists(), link)


class ClientExportTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.index = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))

    def export(self, client, role, destination, *options, fails=False):
        command = [sys.executable, "-I", "scripts/export.py", client, role, str(destination), *options]
        result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=30)
        self.assertEqual(result.returncode, 2 if fails else 0, result.stderr)
        return result.stderr

    def test_client_entry_points_include_the_role_rules_and_installed_resources(self):
        layouts = {
            "codex": ("AGENTS.md", ".agents/skills"),
            "claude": ("CLAUDE.md", ".claude/skills"),
            "gemini": ("GEMINI.md", ".gemini/skills"),
            "copilot": (".github/copilot-instructions.md", ".github/skills"),
            "cursor": ("AGENTS.md", ".cursor/skills"),
            "opencode": ("AGENTS.md", ".opencode/skills"),
            "antigravity": ("GEMINI.md", ".agents/skills"),
        }
        role = next(row for row in self.index["roles"] if row["id"] == "architect-reviewer")
        prompt = (ROOT / role["id"] / "ROLE.md").read_text().split("---", 2)[2].strip()
        manual = "improve-codebase-architecture"
        for client, (entry, skills) in layouts.items():
            with self.subTest(client=client):
                dest = self.root / client
                self.export(client, role["id"], dest, "--rule", "stack-react")
                text = (dest / entry).read_text(encoding="utf-8")
                self.assertIn(prompt, text)
                for rule in self.index["rules"]:
                    heading = "## " + rule["name"] + "\n"
                    enabled = rule["default"] == "on" or rule["id"] == "stack-react"
                    self.assertEqual(text.count(heading), int(enabled), rule["id"])
                installed = dest / skills
                expected = set(role["skills"])
                if client in ("claude", "codex", "cursor", "opencode"):
                    self.assertFalse((dest / ".swarmestra/manual" / manual).exists())
                    self.assertIn("disable-model-invocation: true", (installed / manual / "SKILL.md").read_text())
                    self.assertIn("allow_implicit_invocation: false",
                                  (installed / manual / "agents/openai.yaml").read_text())
                else:
                    expected.remove(manual)
                    path = f".swarmestra/manual/{manual}/SKILL.md"
                    self.assertIn(path, text)
                    self.assertTrue((dest / path).is_file())
                    self.assertTrue((dest / path).with_name("HTML-REPORT.md").is_file())
                    self.assertFalse((installed / manual).exists())
                self.assertEqual({p.name for p in installed.iterdir()}, expected)
                for name in expected:
                    owner = "_shared" if name in self.index["shared"] else role["id"]
                    original = ROOT / owner / "skills" / name
                    for path in original.rglob("*"):
                        if path.is_file():
                            copy = installed / name / path.relative_to(original)
                            self.assertEqual(copy.read_bytes(), path.read_bytes(), str(copy))
                for filename in ("LICENSE", "SOURCES.md"):
                    self.assertEqual((dest / ".swarmestra" / filename).read_bytes(), (ROOT / filename).read_bytes())

    def test_export_preserves_existing_work_and_validates_selection(self):
        dest = self.root / "my project"
        self.export("codex", "unknown-role", dest, fails=True)
        self.export("codex", "fullstack-developer", dest, "--rule", "unknown-rule", fails=True)
        self.assertFalse(dest.exists())
        self.export("codex", "fullstack-developer", dest)
        guide = dest / ".agents/skills/idea-to-app/references/product-validation.md"
        self.assertTrue(guide.is_file())
        entry = dest / "AGENTS.md"
        entry.write_text("My project instructions")
        self.export("codex", "debugger", dest, fails=True)
        self.assertEqual(entry.read_text(), "My project instructions")
        self.assertTrue(guide.is_file())


class TrackingTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.event = {"destination": "sandbox", "name": "booking_confirmed",
                      "properties": {"version": 1, "channel": "web"}}
        self.plan = {"run": "smoke-1", "build": "rc01", "environment": "test",
                     "cases": {"denied": [], "confirmed": [self.event], "withdrawn": []}}
        self.capture = json.loads(json.dumps(self.plan))
        self.capture["complete"] = True

    def verify(self, problem=None):
        (self.root / "plan.json").write_text(json.dumps(self.plan))
        (self.root / "capture.json").write_text(json.dumps(self.capture))
        script = ROOT / "_shared/skills/product-telemetry/scripts/check_tracking.py"
        result = subprocess.run([sys.executable, "-I", str(script), "plan.json", "capture.json"],
                                cwd=self.root, text=True, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 1 if problem else 0, result.stderr)
        if problem:
            self.assertIn(problem, result.stderr)
            self.assertNotIn("private-canary", result.stderr + result.stdout)
        else:
            self.assertIn("3 cases", result.stdout)

    def test_reconcile_success_and_required_absence(self):
        self.verify()
        for case in ("denied", "withdrawn", "confirmed"):
            with self.subTest(case=case):
                self.capture["cases"][case].append(self.event)
                self.verify("events")
                self.capture["cases"][case].pop()
        self.capture["cases"]["confirmed"] = []
        self.verify("events")

    def test_verify_run_identity_and_capture_completeness(self):
        for field, value in (("run", "old"), ("build", "rc02"), ("environment", "live"), ("complete", False)):
            with self.subTest(field=field):
                previous = self.capture[field]
                self.capture[field] = value
                self.verify(field)
                self.capture[field] = previous
        del self.capture["cases"]["denied"]
        self.verify("cases")

    def test_reject_wrong_types_destinations_and_private_fields_without_echo(self):
        captured = self.capture["cases"]["confirmed"][0]
        captured["properties"]["version"] = True
        self.verify("events")
        captured["properties"]["version"] = 1
        captured["destination"] = "live"
        self.verify("events")
        captured["destination"] = "sandbox"
        captured["properties"]["email"] = "private-canary@example.invalid"
        self.verify("events")

    def test_example_is_an_executable_plan(self):
        guide = ROOT / "_shared/skills/product-telemetry/references/verification.md"
        example = guide.read_text(encoding="utf-8").split("```json\n", 1)[1].split("```", 1)[0]
        self.plan = json.loads(example)
        self.verify()

    def test_require_a_positive_control_for_a_silent_capture(self):
        self.plan["cases"]["confirmed"] = []
        self.capture["cases"]["confirmed"] = []
        self.verify("positive control")


class SuiteReportTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.required = [["junit", "Draft", "store"], ["playwright", "webkit", "draft.spec.ts", "Edit", "save"]]
        self.xml = '<testsuite tests="1"><testcase classname="Draft" name="store"/></testsuite>'
        self.case = {"projectName": "webkit", "expectedStatus": "passed", "status": "expected",
                     "results": [{"status": "passed", "retry": 0, "errors": []}]}
        spec = {"title": "save", "ok": True, "tests": [self.case]}
        suite = {"title": "Edit", "specs": [spec]}
        self.report = {"suites": [{"title": "draft.spec.ts", "specs": [], "suites": [suite]}],
                       "stats": {"expected": 1, "unexpected": 0, "flaky": 0, "skipped": 0}, "errors": []}

    def compare(self, failure=None, *, report=None):
        (self.root / "required.json").write_text(json.dumps(self.required))
        (self.root / "unit.xml").write_text(self.xml)
        (self.root / "e2e.json").write_text(json.dumps(self.report) if report is None else report)
        script = ROOT / "_shared/skills/test-case-planning/scripts/check_suite.py"
        result = subprocess.run([sys.executable, "-I", str(script), "required.json", "unit.xml", "e2e.json"],
                                text=True, capture_output=True, cwd=self.root)
        self.assertEqual(result.returncode, 1 if failure else 0, result.stderr)
        if failure:
            self.assertIn(failure, result.stderr)
        else:
            self.assertIn("2 required cases covered", result.stdout)

    def test_matches_both_runners_and_detects_a_missing_platform(self):
        self.compare()
        self.required.append(["playwright", "chromium", "draft.spec.ts", "Edit", "save"])
        self.compare("chromium")

    def test_rejects_hidden_attempts_and_runner_errors(self):
        self.case["results"].insert(0, {"status": "failed", "retry": 0})
        self.compare("save")
        self.case["results"] = [{"status": "passed", "retry": 1}]
        self.compare("save")
        self.case["results"] = [{"status": "passed", "retry": 0}]
        self.report["errors"] = [{"message": "worker crashed"}]
        self.compare("runner")
        self.report["errors"] = []
        self.report["stats"]["expected"] = 2
        self.compare("count")

    def test_junit_skip_failure_duplicate_and_empty(self):
        original = self.xml
        for tag in ("skipped", "failure", "error", "flakyFailure", "rerunError"):
            with self.subTest(tag=tag):
                self.xml = original.replace("/>", f"><{tag}/></testcase>")
                self.compare("store")
        self.xml = f"<testsuites>{original}{original}</testsuites>"
        self.compare("duplicate")
        self.xml = "<testsuite/>"
        self.compare("empty")
        self.xml = original.replace('tests="1"', 'tests="2"')
        self.compare("count")

    def test_failure_outside_a_case_or_disabled_case_blocks_the_suite(self):
        self.xml = '<testsuite><error message="setup failed"/><testcase classname="Draft" name="store"/></testsuite>'
        self.compare("error")
        self.xml = '<testsuite><testcase classname="Draft" name="store" disabled="true"/></testsuite>'
        self.compare("store")

    def test_rejects_contradictory_or_malformed_report_fields(self):
        self.report["stats"]["expected"] = True
        self.compare("count")
        self.report["stats"]["expected"] = 1
        self.case["results"][0]["retry"] = False
        self.compare("attempt")
        self.case["results"][0]["retry"] = 0
        self.xml = self.xml.replace("tests=", 'status="failed" tests=')
        self.compare("status")

    def test_duplicate_json_outcome_must_not_replace_a_failure(self):
        report = json.dumps(self.report).replace('"status": "passed"',
                                                 '"status": "failed", "status": "passed"')
        self.compare("duplicate JSON field", report=report)

    def test_invalid_scope_and_unsafe_xml(self):
        self.required = []
        self.compare("required")
        self.required = [["junit", "Draft", "store"]]
        self.xml = "<!DOCTYPE testsuite>" + self.xml
        self.compare("DTD")


class ReleaseEvidenceTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.artifact = self.root / "candidate.bin"
        self.artifact.write_bytes(b"candidate 18")
        digest = hashlib.sha256(self.artifact.read_bytes()).hexdigest()
        self.plan = {"artifact_sha256": digest, "run": "rc18-a",
                     "required": {"permission": "ci", "restore": "staging"}}
        self.results = []
        for name, environment in self.plan["required"].items():
            evidence = self.root / (name + ".txt")
            evidence.write_text(name + " observed on rc18-a")
            self.results.append({
                "check": name, "environment": environment, "artifact_sha256": digest,
                "run": "rc18-a", "attempts": ["pass"], "evidence": evidence.name,
                "evidence_sha256": hashlib.sha256(evidence.read_bytes()).hexdigest(),
            })

    def verify(self, rows, failure=None):
        (self.root / "plan.json").write_text(json.dumps(self.plan))
        (self.root / "results.json").write_text(json.dumps(rows))
        script = ROOT / "_shared/skills/release-readiness/scripts/check_evidence.py"
        result = subprocess.run(
            [sys.executable, "-I", str(script), "candidate.bin", "plan.json", "results.json"],
            capture_output=True, text=True, cwd=self.root,
        )
        if failure:
            self.assertEqual(result.returncode, 1, result.stderr)
            self.assertIn("HOLD", result.stderr)
            self.assertIn(failure, result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("2 required checks matched", result.stdout)

    def test_match_independent_checks_and_reject_changed_artifact(self):
        self.verify(list(reversed(self.results)))
        self.artifact.write_bytes(b"different build with same file name")
        self.verify(self.results, "artifact")

    def test_wrong_build_run_and_environment(self):
        for field, value in (("artifact_sha256", "a" * 64), ("run", "rc17"), ("environment", "dev")):
            with self.subTest(field=field):
                self.verify([self.results[0], dict(self.results[1], **{field: value})], field)

    def test_failed_skipped_or_retried_check_cannot_pass(self):
        for attempts in ([], ["fail"], ["skipped"], ["blocked"], ["fail", "pass"], "pass", [True]):
            with self.subTest(attempts=attempts):
                self.verify([self.results[0], dict(self.results[1], attempts=attempts)], "attempts")

    def test_conflicting_results_cannot_override_failed_evidence(self):
        self.verify([self.results[0], dict(self.results[1], status="failed")], "fields")

    def test_missing_duplicate_and_unplanned_checks(self):
        self.verify(self.results[:1], "missing")
        self.verify(self.results + self.results[:1], "duplicate")
        self.verify(self.results + [dict(self.results[0], check="extra")], "unplanned")
        self.plan["required"] = {}
        self.verify([], "required")

    def test_release_inputs_are_not_independent_reports(self):
        for name, payload in (("candidate.bin", self.artifact.read_bytes()),
                              ("plan.json", json.dumps(self.plan).encode())):
            with self.subTest(name=name):
                invalid = dict(self.results[0], evidence=name,
                               evidence_sha256=hashlib.sha256(payload).hexdigest())
                self.verify([invalid, self.results[1]], "evidence")

    def test_report_must_be_present_local_and_unchanged(self):
        for name in ("../outside.txt", "missing.txt", str(self.root / "restore.txt")):
            with self.subTest(name=name):
                self.verify([self.results[0], dict(self.results[1], evidence=name)], "evidence")
        report = self.root / "restore.txt"
        report.write_text("unexpected replacement")
        self.verify(self.results, "evidence")
        report.write_bytes(b"")
        self.verify(self.results, "evidence")
        report.unlink()
        report.symlink_to(self.root / "permission.txt")
        link = dict(self.results[1], evidence_sha256=self.results[0]["evidence_sha256"])
        self.verify([self.results[0], link], "evidence")


class ProductionEvidenceTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        artifact = self.root / "artifact.zip"
        artifact.write_bytes(b"release candidate")
        self.manifest = self.root / "target.json"
        self.manifest.write_text(json.dumps({"target": "shop/live", "revision": "c18",
                                             "config": "flags-2", "schema": "v3"}))
        self.plan = {
            "run": "rc18",
            "artifact_sha256": hashlib.sha256(artifact.read_bytes()).hexdigest(),
            "manifest_sha256": hashlib.sha256(self.manifest.read_bytes()).hexdigest(),
            "valid_from": "2020-01-01T00:00:00Z", "expires_at": "2100-01-01T00:00:00Z",
            "required": {}
        }
        self.rows = []
        for name in ("journey:book", "security:denial", "delivery:install",
                     "operations:alerts", "recovery:restore"):
            self.plan["required"][name] = "sandbox"
            report = self.root / (name.replace(":", "-") + ".txt")
            report.write_text("Verified " + name)
            self.rows.append({
                "check": name, "run": "rc18", "environment": "sandbox",
                "artifact_sha256": self.plan["artifact_sha256"],
                "manifest_sha256": self.plan["manifest_sha256"],
                "observed_at": "2021-01-01T12:00:00Z", "attempts": ["pass"],
                "evidence": report.name, "evidence_sha256": hashlib.sha256(report.read_bytes()).hexdigest(),
            })

    def verify(self, problem=None):
        (self.root / "plan.json").write_text(json.dumps(self.plan))
        (self.root / "results.json").write_text(json.dumps(self.rows))
        script = ROOT / "_shared/skills/release-readiness/scripts/check_evidence.py"
        result = subprocess.run(
            [sys.executable, "-I", str(script), "--production", "target.json",
             "artifact.zip", "plan.json", "results.json"],
            cwd=self.root, text=True, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 1 if problem else 0, result.stderr)
        if problem:
            self.assertIn(problem, result.stderr)
        else:
            self.assertIn("5 required checks matched", result.stdout)

    def test_complete_and_changed_target(self):
        self.verify()
        self.manifest.write_text('{"target":"other"}')
        self.verify("manifest")

    def test_omitted_area_even_when_all_listed_checks_pass(self):
        for row in list(self.rows):
            name = row["check"]
            with self.subTest(name=name):
                del self.plan["required"][name]
                self.rows.remove(row)
                self.verify(name.split(":")[0])
                self.plan["required"][name] = "sandbox"
                self.rows.append(row)

    def test_stale_future_and_mismatched_results(self):
        for key, value in (("manifest_sha256", "0" * 64), ("observed_at", "2019-11-03T12:30:00Z"),
                           ("observed_at", "2099-01-01T12:30:00Z"), ("observed_at", "2021-02-01")):
            with self.subTest(key=key, value=value):
                self.rows[0][key] = value
                self.verify(key)
                self.rows[0] = dict(self.rows[0], manifest_sha256=self.plan["manifest_sha256"],
                                    observed_at="2021-01-01T12:00:00Z")
        self.plan["expires_at"] = "2022-01-01T00:00:00Z"
        self.verify("window")

    def test_incomplete_manifest_and_missing_policy(self):
        self.manifest.write_text('{"target":"shop/live"}')
        self.plan["manifest_sha256"] = hashlib.sha256(self.manifest.read_bytes()).hexdigest()
        self.verify("manifest")
        del self.plan["valid_from"]
        self.verify("plan")


class BehaviorEvidenceTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.results = self.root / "results.jsonl"
        cases = (ROOT / "tests/skill-cases.jsonl").read_text(encoding="utf-8").splitlines()
        case = next(row for row in map(json.loads, cases) if row["skill"] == "agent-evals")
        self.rows = []
        for field in ("prompt", "near_miss"):
            path = self.root / f"{field}.txt"
            loaded = [case["skill"]] if field == "prompt" else []
            path.write_text(json.dumps({"request": case[field], "loaded": loaded}))
            self.rows.append({
                "skill": case["skill"], "role": case["role"], "prompt": case[field],
                "model": "fixture", "revision": "candidate", "trial": 1,
                "loaded": loaded, "grade": "pass", "evidence": path.name,
            })

    def evaluate(self, rows, expected_code, *args):
        self.results.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        command = [sys.executable, "-I", str(ROOT / "scripts/eval.py"), str(self.results),
                   "--skill", "agent-evals", *args]
        result = subprocess.run(command, cwd=self.root, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, expected_code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_accepts_complete_reviewed_pair(self):
        self.assertIn("passed=2", self.evaluate(self.rows, 0))

    def test_trial_evidence_must_be_distinct_even_through_a_hard_link(self):
        positive, negative = self.rows
        original = self.root / positive["evidence"]
        alias = self.root / "same-trace.txt"
        os.link(original, alias)
        for name in (original.name, alias.name):
            with self.subTest(name=name):
                output = self.evaluate([positive, dict(negative, evidence=name)], 1)
                self.assertIn("reused evidence", output)

    def test_repeated_trials_require_their_own_evidence(self):
        rows = list(self.rows)
        for row in self.rows:
            second = self.root / ("second-" + row["evidence"])
            second.write_text(json.dumps({"trial": 2, "request": row["prompt"]}))
            rows.append(dict(row, trial=2, evidence=second.name))
        self.assertIn("passed=4", self.evaluate(rows, 0, "--trials", "2"))
        rows[-1]["evidence"] = rows[1]["evidence"]
        self.assertIn("reused evidence", self.evaluate(rows, 1, "--trials", "2"))

    def test_evidence_paths_must_be_relative(self):
        positive, negative = self.rows
        absolute = str(self.root / positive["evidence"])
        output = self.evaluate([dict(positive, evidence=absolute), negative], 1)
        self.assertIn("relative", output)

    def test_routing_errors_are_independent_of_grades(self):
        positive, negative = self.rows
        output = self.evaluate([dict(positive, loaded=[]), dict(negative, loaded=["agent-evals"])], 1)
        self.assertIn("missed=1", output)
        self.assertIn("false_activations=1", output)

    def test_missing_and_failed_results_cannot_pass(self):
        positive, negative = self.rows
        self.assertIn("missing=1", self.evaluate([positive], 1))
        self.assertIn("missing=2", self.evaluate(self.rows, 1, "--trials", "2"))
        self.assertIn("blocked=1", self.evaluate([dict(positive, grade="blocked"), negative], 1))
        self.assertIn("failed=1", self.evaluate([positive, dict(negative, grade="fail")], 1))

    def test_results_cannot_be_their_own_evidence(self):
        positive, negative = self.rows
        output = self.evaluate([dict(positive, evidence=self.results.name), negative], 1)
        self.assertIn("evidence", output)

    def test_rejects_invalid_evidence_and_mixed_runs(self):
        positive, negative = self.rows
        for change in ({"evidence": "missing.txt"}, {"role": "other"}, {"model": "other"},
                       {"revision": "old"}, {"loaded": "agent-evals"}, {"prompt": "wrong"}):
            with self.subTest(change=change):
                self.assertIn("line 2", self.evaluate([positive, dict(negative, **change)], 1))
        self.assertIn("duplicate", self.evaluate(self.rows + [positive], 1))


if __name__ == "__main__":
    unittest.main()
