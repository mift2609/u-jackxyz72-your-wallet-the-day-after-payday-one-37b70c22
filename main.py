# Entry: one honest line from the wallet, the day after payday.
import os

ENTRY = (
    "Yesterday I held a full paycheck; today I'm guarding $3.17, a bus token, "
    "and the receipt for 'one small treat' that was actually rent, new shoes, "
    "and my cousin's wedding envelope."
)
LIMIT = 200


def main():
    assert 1 <= len(ENTRY) <= LIMIT, f"entry length {len(ENTRY)} outside 1..{LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
