"""Build the format-1 catalog used by Swarmestra. Run with python3 -I."""
import json
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import unquote, urlsplit


def check_tree():
    for directory, dirs, files in os.walk("."):
        for name in dirs + files:
            path = Path(directory, name)
            if path.is_symlink():
                raise ValueError(f"symlink: {path}")
        if directory == "." and ".git" in dirs:
            dirs.remove(".git")


def document(path, required):
    # The desktop reader consumes one scalar per line. Nested metadata is
    # portable YAML for other clients and never participates in routing.
    text = path.read_text(encoding="utf-8")
    match = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not match or not match[2].strip():
        raise ValueError(f"{path}: missing frontmatter or body")
    meta = {}
    for line in match[1].splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        if line[0].isspace():
            if next(reversed(meta), None) != "metadata" or not re.match(r"^  [\w-]+: \S", line):
                raise ValueError(f"{path}: use a single line for routing fields")
            continue
        key, sep, value = line.partition(":")
        value = value.strip()
        if not sep or not re.fullmatch(r"[\w-]+", key) or key in meta:
            raise ValueError(f"{path}: invalid or duplicate key {key}")
        if value.startswith(('"', "'")):
            if len(value) < 2 or value[-1] != value[0]:
                raise ValueError(f"{path}: unmatched quote for {key}")
            value = value[1:-1].strip()
        elif ": " in value or " #" in value or value.startswith((">", "|", "#")):
            raise ValueError(f"{path}: use a quoted single line for {key}")
        meta[key] = value
    for key in required:
        if not meta.get(key):
            raise ValueError(f"{path}: missing {key}")
    return meta, match[2]


def check_links(path, root, links):
    for link in sorted(set(links)):
        url = urlsplit(link)
        if url.scheme in ("https", "http", "mailto") or link.startswith("#"):
            continue
        target = (path.parent / unquote(url.path)).resolve()
        if url.scheme or url.netloc or root not in target.parents or not target.exists():
            raise ValueError(f"{path}: missing or external local resource {link}")


def check_references(path, body):
    root = path.parent.resolve()
    links = re.findall(r"(?<![\w./-])(?:references|scripts|templates|examples|assets)/[\w./-]+\.\w+", body)
    if path.parent.name == "output-eval":
        for rubric in re.findall(r"\b(?:quality|rag|safety|agent)/[A-Z_]+\b", body):
            links.append(f"references/{rubric}.md")
    check_links(path, root, links)
    for page in sorted(path.parent.rglob("*.md")):
        content = body if page == path else page.read_text(encoding="utf-8")
        # Fenced templates show links from a future user project.
        fence = r"^ *(~{3,}|`{3,})[^\n]*\n.*?^ *\1 *$"
        prose = re.sub(fence, "", content, flags=re.M | re.S)
        check_links(page, root, re.findall(r"\]\(([^)\s]+)\)", prose))


def check_identity(path, identifier, meta, display_names):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", identifier):
        raise ValueError(f"{path}: invalid catalog id {identifier}")
    name = " ".join(meta["name"].split()).casefold()
    if name in display_names:
        raise ValueError(f"{path}: duplicate display name {meta['name']}")
    display_names.add(name)


def read_skills(folder, descriptions):
    names = []
    for child in sorted(folder.iterdir()):
        if child.name.startswith(".") or not child.is_dir():
            continue
        name = child.name
        path = child / "SKILL.md"
        if len(name) > 64 or not re.fullmatch("[a-z0-9]+(?:-[a-z0-9]+)*", name):
            raise ValueError(f"{path}: invalid skill directory")
        if name in descriptions:
            raise ValueError(f"{path}: duplicate skill id {name}")
        meta, body = document(path, ("name", "description"))
        if meta["name"] != name:
            raise ValueError(f"{path}: name must match folder")
        description = meta["description"]
        if len(description) > 1024 or re.search("[<>]", description):
            raise ValueError(f"{path}: invalid description")
        check_references(path, body)
        descriptions[name] = description
        names.append(name)
    return names


def build_index():
    check_tree()
    descriptions = {}
    shared = read_skills(Path("_shared/skills"), descriptions)
    roles = []
    role_names = set()
    for folder in sorted(Path(".").iterdir()):
        if not folder.is_dir() or folder.name.startswith(".") or folder.name == "_shared":
            continue
        path = folder / "ROLE.md"
        skills = folder / "skills"
        if not path.is_file() and not skills.is_dir():
            continue
        meta, _ = document(path, ("name", "description", "domain"))
        check_identity(path, folder.name, meta, role_names)
        tier = meta.get("model-tier")
        if tier is not None and tier not in ("light", "standard", "deep"):
            raise ValueError(f"{path}: unsupported model-tier {tier}")
        names = read_skills(skills, descriptions) if skills.is_dir() else []
        for item in meta.get("shared-skills", "").split(","):
            name = item.strip()
            if not name:
                continue
            if name not in shared or name in names:
                raise ValueError(f"{path}: missing or duplicate shared skill {name}")
            names.append(name)
        role = {"id": folder.name, "name": meta["name"], "description": meta["description"],
                "domain": meta["domain"], "source": meta.get("source", ""), "skills": names}
        if tier:
            role["model-tier"] = tier
        roles.append(role)
    if not roles:
        raise ValueError("catalog needs at least one role")
    rules = []
    rule_names = set()
    for path in sorted(Path("_rules").glob("*.md")):
        meta, _ = document(path, ("name", "category", "default", "description"))
        check_identity(path, path.stem, meta, rule_names)
        if meta["default"] not in ("on", "off"):
            raise ValueError(f"{path}: default must be on or off")
        if meta["default"] == "off" and not meta.get("when"):
            raise ValueError(f"{path}: missing when")
        keys = ("name", "category", "default", "description", "when", "source")
        rules.append({"id": path.stem, **{key: meta.get(key, "") for key in keys}})
    if not rules:
        raise ValueError("_rules: expected at least one rule")
    return {"format": 1, "roles": roles, "rules": rules, "shared": shared,
            "skills": dict(sorted(descriptions.items()))}


def encode(data):
    return json.dumps(data, indent=1, ensure_ascii=False).encode("utf-8")


def publish_index(payload):
    target = Path("index.json")
    if target.exists() and target.read_bytes() == payload:
        return
    with tempfile.NamedTemporaryFile(dir=".", delete=False) as out:
        tmp = Path(out.name)
    try:
        tmp.write_bytes(payload)
        tmp.chmod(0o644)
        tmp.replace(target)
    finally:
        tmp.unlink(missing_ok=True)


if __name__ == "__main__":
    try:
        index = build_index()
        publish_index(encode(index))
        print(f"index.json: {len(index['roles'])} roles, {len(index['skills'])} skills, {len(index['rules'])} rules")
    except (ValueError, OSError) as error:
        raise SystemExit(str(error))
