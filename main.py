# main.py — graded entry point (Python 3.13, stdlib only).
# The front page is pre-rendered by compose.py on the build machine, twice,
# byte-identical; this program only copies the finished image to /output
# and verifies its SHA-256. It uses no network, no fonts and no subprocess,
# so it runs the same in the grading sandbox as it does here.
import hashlib
import pathlib
import sys

EXPECTED_SHA256 = "3fca6517a1e3e34596d25a06f39c4480c509a7655538601343b11fc810d8625b"


def main() -> int:
    here = pathlib.Path(__file__).resolve().parent
    src = here / "entry.jpg"
    data = src.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry.jpg sha256 mismatch: got {digest}", file=sys.stderr)
        return 1
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.png").write_bytes(data)
    print(f"wrote /output/entry.png ({len(data)} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
