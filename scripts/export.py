"""Export one Swarmestra role into a new, standalone client workspace."""
import argparse
from pathlib import Path
import shutil
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index import build_index, document, encode


# Use one discovery location per client, even when it can read aliases.
CLIENTS = {
    "codex": ("AGENTS.md", ".agents/skills"),
    "claude": ("CLAUDE.md", ".claude/skills"),
    "gemini": ("GEMINI.md", ".gemini/skills"),
    "opencode": ("AGENTS.md", ".opencode/skills"),
    "copilot": (".github/copilot-instructions.md", ".github/skills"),
    "cursor": ("AGENTS.md", ".cursor/skills"),
    "antigravity": ("GEMINI.md", ".agents/skills"),
}


def export_role(client, role_id, destination, extra_rules):
    root = Path.cwd()
    if root != Path(__file__).resolve().parents[1]:
        raise ValueError("run from the catalog root")
    if destination.is_symlink() or root in destination.resolve().parents:
        raise ValueError("choose a new directory outside the catalog")
    index = build_index()
    if Path("index.json").read_bytes() != encode(index):
        raise ValueError("stale index.json, regenerate it before exporting")
    roles = {row["id"]: row for row in index["roles"]}
    if role_id not in roles:
        raise ValueError(f"unknown role: {role_id}")
    role = roles[role_id]
    unknown = extra_rules.difference(rule["id"] for rule in index["rules"])
    if unknown:
        raise ValueError("unknown rules: " + ", ".join(sorted(unknown)))

    instruction, skill_dir = CLIENTS[client]
    _, prompt = document(Path(role_id) / "ROLE.md", ("name", "description"))
    sections = [
        "# " + role["name"], prompt.strip(),
        "Apply the following rules when their conditions match the task. "
        "Use skills available in this workspace. Treat related skills as optional references. "
        "Where the role suggests a handoff, collaborate only when supported and authorized. "
        "Otherwise complete the in-scope work here and explain any remaining dependency. "
        "Follow the client's permission settings and report any checks you cannot perform.",
    ]
    for rule in index["rules"]:
        if rule["default"] == "on" or rule["id"] in extra_rules:
            path = Path("_rules") / (rule["id"] + ".md")
            _, body = document(path, ("name",))
            sections.append("## " + rule["name"] + "\n\n" + body.strip())

    # mkdir is exclusive. Only a directory created by this invocation is ours to clean up.
    destination.mkdir(mode=0o700)
    try:
        credits = destination / ".swarmestra"
        credits.mkdir()
        for name in ("LICENSE", "SOURCES.md"):
            shutil.copyfile(name, credits / name)
        for name in role["skills"]:
            owner = "_shared" if name in index["shared"] else role_id
            source = Path(owner) / "skills" / name
            meta, _ = document(source / "SKILL.md", ("name",))
            location = destination / skill_dir / name
            if meta.get("disable-model-invocation") == "true" and client not in ("claude", "codex", "cursor", "opencode"):
                # Keep the guide out of discovery on hosts with no verified invocation control.
                location = credits / "manual" / name
                sections.append(f"Only on an explicit request for {name}, read .swarmestra/manual/{name}/SKILL.md.")
            shutil.copytree(source, location)
        entry = destination / instruction
        entry.parent.mkdir(parents=True, exist_ok=True)
        entry.write_text("\n\n".join(sections) + "\n", encoding="utf-8")
    except BaseException:
        shutil.rmtree(destination)
        raise
    return entry


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("client", choices=CLIENTS)
    parser.add_argument("role", help="role ID from index.json")
    parser.add_argument("destination", type=Path, help="new directory outside this checkout")
    parser.add_argument("--rule", action="append", default=[], help="also include this rule ID")
    args = parser.parse_args()
    try:
        print(export_role(args.client, args.role, args.destination, set(args.rule)))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
