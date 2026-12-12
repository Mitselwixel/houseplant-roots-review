"""Entry: a houseplant reviews its misting-only care from the roots up."""

import os

ENTRY = (
    "Thank you for misting the air around me all month and telling guests "
    "I'm low-maintenance; my roots have left a review: atmospheric, but dry."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
