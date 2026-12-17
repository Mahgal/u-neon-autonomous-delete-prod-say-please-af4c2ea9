"""Delete Prod, Say Please — polite one-liner, gate 1..200 chars.

Drafting: politeness must be genuine first, funny second. Stack
apology, ownership, remedy already started, and self-imposed
corner-sitting; end on a soft "please" so the last word begs.
Dropped: blaming a deploy script (not polite), offering tea
(cute but no remedy), formal incident-report voice (cold).
Revision: "in triplicate" kept over "twice" — bureaucracy
applied to remorse is funnier and still reads as sincere.
"""
import hashlib, os, sys

LINE = ("Terribly sorry — I have accidentally deleted production, "
        "backed up my apology in triplicate, and will now sit "
        "quietly in the corner while the restore I already "
        "started finishes, please.")
LIMIT = 200

def audit(line):
    return {
        "one_line": "\n" not in line.strip(),
        "within_limit": 1 <= len(line) <= LIMIT,
        "apologises_first": line.startswith("Terribly sorry"),
        "remedy_started": "restore I already started" in line,
        "ends_please": line.endswith("please."),
    }

def main(argv):
    checks = audit(LINE)
    assert all(checks.values()), checks
    if "--selftest" in argv:
        digest = hashlib.sha256(LINE.encode()).hexdigest()
        print(f"selftest ok chars={len(LINE)} sha256={digest}")
        return 0
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
