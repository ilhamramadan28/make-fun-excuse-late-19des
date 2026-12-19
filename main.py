import os

TEXT = (
    "LateAgain — boss-ready excuses for being late to work, in 10 seconds.\n"
    "Pick your disaster and tone (apologetic, funny, or suspiciously "
    "professional), then send straight to Slack or email in one tap. "
    "Today's favorite: 'Sorry I'm late; my houseplant staged an "
    "intervention about my work-life balance and hid my keys until "
    "I listened.'\n"
    "Save winners, block repeats, and track which lines your boss "
    "actually bought. Download LateAgain and arrive late like you "
    "meant it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
