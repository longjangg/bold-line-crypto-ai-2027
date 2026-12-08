"""One bold line: a crypto and AI prediction for 2027.

Prediction (133 chars, gate is 1-200): a concrete, checkable claim
about AI agents and crypto compounding in 2027.
"""
import os
from pathlib import Path

PREDICTION = (
    "By the end of 2027, the top-earning AI agent on-chain will have "
    "paid out more in USDC to human collaborators than it kept for itself."
)


def main() -> None:
    text = PREDICTION.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"prediction must be 1-200 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("prediction must not be only whitespace")
    if "\n" in text:
        raise SystemExit("prediction must be a single line of text")
    if text.count(".") != 1:
        raise SystemExit("prediction must be exactly one sentence")
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or Path(__file__).resolve().parent / "output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(text, encoding="utf-8")
    os.chmod(output_path, 0o644)
    print(f"Wrote {len(text)} characters to {output_path}")


if __name__ == "__main__":
    main()
