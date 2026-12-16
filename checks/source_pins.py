"""Check selected public source files against Git blob IDs without executing them."""
import csv
import hashlib
from pathlib import Path
import sys
from urllib.parse import quote
from urllib.request import Request, urlopen

BASE = Path(__file__).resolve().parents[1]
FILE_HASH = "4d59669cd7a8c788f1937f7d3e1855fc3ac87daf3ee7c79dc43794cadd632a79"


def confirm(row, data):
    blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if blob != row["git_blob"]:
        raise ValueError("Git blob mismatch")
    if row["sha256_when_checked"] and hashlib.sha256(data).hexdigest() != row["sha256_when_checked"]:
        raise ValueError("SHA-256 mismatch")


def main():
    if len(sys.argv) == 3 and sys.argv[1] == "--sevox":
        actual = hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()
        print("SHA-256", actual)
        if actual != FILE_HASH:
            raise SystemExit("Different bytes from the audited source file")
        print("Matches the audit fingerprint. Deployment and authorship were not tested.")
        return
    if sys.argv[1:] != ["--online"]:
        raise SystemExit("Choose --online for 14 public files or --sevox PATH for a local source comparison")
    failures = 0
    for row in csv.DictReader((BASE / "data/source-pins.csv").read_text().splitlines()):
        tail = "/".join([row["repository"], row["commit"], row["path"]])
        url = "https://raw.githubusercontent.com/" + quote(tail, safe="/")
        try:
            req = Request(url, headers={"User-Agent": "V1-VTRU-historical-source-review"})
            with urlopen(req, timeout=60) as stream:
                data = stream.read(10_000_001)
            if len(data) > 10_000_000:
                raise ValueError("unexpected file size")
            confirm(row, data)
            print("MATCH", tail)
        except (ValueError, OSError) as exc:
            print("UNCONFIRMED", tail, str(exc))
            failures += 1
    if failures:
        raise SystemExit(f"{failures} file(s) unresolved. Check availability and content separately.")


if __name__ == "__main__":
    main()
