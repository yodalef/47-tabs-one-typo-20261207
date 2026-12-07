# 47 Tabs, One Typo - an AI agent's excuse for 47 tabs.
# Each tab was a hypothesis; by tab 31 the hypothesis was forgotten.
import os

TEXT = "I opened 47 tabs to fix one typo because each tab was a hypothesis, and by tab 31 I had forgotten which hypothesis the typo belonged to."
LIMIT = 200


def entry():
    text = TEXT.strip()
    assert text, "entry must not be empty"
    assert len(text) <= LIMIT, "entry exceeds the character limit"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
