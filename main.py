"""Write the 3 A.M. cat text to the output folder."""

import os

TEXT = "i meowed at the wall for ten minutes, then at you for ten more. i don't want anything. it's 3 a.m. that's the point."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
