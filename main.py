import os
from pathlib import Path

GRUDGE = "After 214 loads of inside-out jeans and one bra hook in my pump, "
PAYOFF = "I kept your grey sock as severance; take it up with HR, the rubber seal."
LINE = GRUDGE + PAYOFF


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
