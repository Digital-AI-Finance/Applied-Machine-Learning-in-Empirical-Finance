"""
Check a refreshed publications.json against the previous snapshot.

Used by the monthly GitHub Actions update (.github/workflows/update-publications.yml).

Exit code 0: nothing changed, or an ordinary change (only new titles, at most
MAX_NEW_TITLES). Exit code 1: an unusual change, i.e. a title disappeared or more
than MAX_NEW_TITLES new titles arrived at once. The workflow then stops without
publishing, so a person can check the list first.

Usage:
    python check_publication_changes.py PREVIOUS.json NEW.json [--accept-unusual]
"""

import json
import os
import sys
from pathlib import Path

from fetch_openalex import normalize_title

MAX_NEW_TITLES = 10


def load(path: Path) -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def titles(data: dict) -> dict:
    """Map normalized title -> displayed title."""
    result = {}
    for pub in data.get("publications", []):
        key = normalize_title(pub.get("title"))
        if key:
            result[key] = pub.get("title", "")
    return result


def compare(previous: dict, new: dict) -> dict:
    """Return added and removed titles and whether the content changed.

    The "generated" timestamp is ignored, so a run without new data
    does not produce a commit.
    """
    old_titles = titles(previous)
    new_titles = titles(new)
    added = sorted(new_titles[k] for k in new_titles.keys() - old_titles.keys())
    removed = sorted(old_titles[k] for k in old_titles.keys() - new_titles.keys())
    changed = (
        previous.get("publications") != new.get("publications")
        or previous.get("statistics") != new.get("statistics")
    )
    return {"added": added, "removed": removed, "changed": changed}


def is_unusual(result: dict, max_new: int = MAX_NEW_TITLES) -> bool:
    return bool(result["removed"]) or len(result["added"]) > max_new


def write_output(name: str, value: str):
    """Pass a value to later workflow steps (no-op outside GitHub Actions)."""
    output_file = os.environ.get("GITHUB_OUTPUT")
    if output_file:
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"{name}={value}\n")


def main(argv: list) -> int:
    args = [a for a in argv if not a.startswith("--")]
    accept_unusual = "--accept-unusual" in argv
    if len(args) != 2:
        print(__doc__)
        return 2

    result = compare(load(Path(args[0])), load(Path(args[1])))

    print(f"New titles: {len(result['added'])}")
    for title in result["added"]:
        print(f"  + {title}")
    print(f"Titles no longer present: {len(result['removed'])}")
    for title in result["removed"]:
        print(f"  - {title}")
    print(f"Content changed: {result['changed']}")

    if is_unusual(result) and not accept_unusual:
        print(
            "\nUnusual change: titles disappeared or more than "
            f"{MAX_NEW_TITLES} new titles arrived. Nothing was published.\n"
            "Check the lists above (and the OpenAlex profiles). If they are fine, "
            "run the workflow by hand with 'accept_unusual_changes' ticked."
        )
        write_output("changed", "false")
        return 1

    write_output("changed", "true" if result["changed"] else "false")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
