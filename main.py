import os

# One sentence, at most 25 words: name the modern job, translate it into
# a kitchen-table image grandma knows (biscuits, a camera, strangers
# watching), and land the laugh on her cooking still winning.
ENTRY = (
    "Grandma, I'm an influencer: companies pay me to taste their biscuits "
    "on camera for strangers and pretend yours aren't still better."
)


def validate(entry):
    """Gate checks: one sentence, <=25 words, 1-200 chars incl. newline."""
    assert entry.endswith("."), "entry must be a single sentence"
    assert entry.count(".") == 1, "entry must be a single sentence"
    words = entry.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(entry) + 1 <= 200, len(entry) + 1
    return entry + "\n"


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
