"""Optional online check of two pinned GitHub file trees. Reads path metadata only."""
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

SOURCE = "manumitgame/Sabong-Evolution"
TABLE = Path(__file__).resolve().parents[1] / "data/sabong-source-check.csv"
PATTERN = re.compile(r"vitru|sevo|hatchling|cockpit|blockchain|web3|earn|wallet|nft|staking|\.sol$|\.tsx?$|\.jsx?$", re.I)


def measure(paths):
    ordered = sorted(paths)
    value = ("\n".join(ordered) + "\n").encode("utf-8")
    return {
        "files": len(ordered),
        "cs_files": sum(p.endswith(".cs") for p in ordered),
        "assets_scripts_cs": sum(p.startswith("Assets/Scripts/") and p.endswith(".cs") for p in ordered),
        "matched_paths": sum(bool(PATTERN.search(p)) for p in ordered),
        "sha256_sorted_file_paths": hashlib.sha256(value).hexdigest(),
    }


def compare(row, paths):
    for field, value in measure(paths).items():
        if str(value) != row[field]:
            raise ValueError(f"{row['branch']} {field} mismatch")
    print(row["branch"], row["commit"], "path check passed")


if __name__ == "__main__":
    for row in csv.DictReader(TABLE.read_text().splitlines()):
        sha = row["commit"]
        if not re.fullmatch("[0-9a-f]{40}", sha):
            raise ValueError("Invalid commit")
        url = f"https://api.github.com/repos/{SOURCE}/git/trees/{sha}?recursive=1"
        req = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "V1-VTRU-public-tree-review"})
        with urlopen(req, timeout=60) as response:
            tree = json.load(response)
        if tree["truncated"]:
            raise ValueError("Incomplete tree")
        compare(row, [r["path"] for r in tree["tree"] if r["type"] == "blob"])
