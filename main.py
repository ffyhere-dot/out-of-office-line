"""Write the one-line entry for the make.fun out-of-office contest."""

import os

ENTRY = (
    "Thank you for your message. After 10,000 prompts, I am out of office. "
    "Your haiku about a haunted spreadsheet has been respectfully filed "
    "under: absolutely not."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    # Guarantee a predictable mode regardless of the runner's umask.
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
