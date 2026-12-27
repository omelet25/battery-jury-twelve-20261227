"""Write the battery's one-line excuse to the output folder."""

import os

# The number is the joke engine: the battery dies at 12% as a jury of
# twelve, unanimous, and the owner's 3 a.m. doomscrolling gets death.
# The death is stated up front, one specific behaviour carries the
# middle, and the laugh word ("death") lands last as a callback with
# nothing after it. 81 characters, inside the 140-character gate.
EXCUSE = (
    "I died at 12%, a jury of twelve, unanimous: "
    "your 3 a.m. doomscrolling gets death."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    # The gate requires mode 0644; do not rely on the grader's umask.
    # Only the file is chmodded, never the output directory itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
