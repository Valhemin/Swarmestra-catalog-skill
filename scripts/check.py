"""Read-only verification of the generated index and marketplace feed."""
import json
from pathlib import Path
import re
import sys

# -I deliberately omits the script directory. Import only our sibling builder.
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from index import build_index, encode


def check_marketplace(path):
    feed = json.loads(path.read_text(encoding="utf-8"))
    packs = feed.get("packs") if isinstance(feed, dict) else None
    if not isinstance(packs, list) or len(packs) > 200:
        raise ValueError(f"{path}: expected a list of up to 200 packs")
    repos, names = set(), set()
    for i, pack in enumerate(packs):
        location = f"{path}[{i}]"
        if not isinstance(pack, dict):
            raise ValueError(f"{location}: expected an object")
        for key in ("repo", "name", "when"):
            if not isinstance(pack.get(key), str) or not pack[key].strip():
                raise ValueError(f"{location}: missing {key}")
        repo, name = pack["repo"].strip(), pack["name"].strip()
        if ".." in repo or not re.fullmatch(r"[\w.-]{1,39}/[\w.-]{1,100}", repo, re.ASCII):
            raise ValueError(f"{location}: invalid repo {repo}")
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]{0,60}", name):
            raise ValueError(f"{location}: invalid name {name}")
        if repo.lower() in repos or name.lower() in names:
            raise ValueError(f"{location}: duplicate name or repo {name} / {repo}")
        names.add(name.lower())
        repos.add(repo.lower())


def main():
    expected = build_index()
    if Path("index.json").read_bytes() != encode(expected):
        raise ValueError("index.json is stale: run python3 -I scripts/index.py")
    check_marketplace(Path("marketplace.json"))
    print(f"catalog ok: {len(expected['roles'])} roles, {len(expected['skills'])} skills "
          f"({len(expected['shared'])} shared), {len(expected['rules'])} rules")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(str(error))
