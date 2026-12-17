"""Write the cat's one-line out-of-office auto-reply to /output/entry.txt."""

import os

REPLY = (
    "My human is on vacation until Monday; the sitter fed me four "
    "minutes late, so I am now legally a stray, and strays do not "
    "answer email."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(REPLY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
