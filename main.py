"""Entry: one funny line about deploying code on a Friday.

The joke: a Friday deploy is not optimism, it is evidence
planting — Monday's standup gets a crime scene to investigate,
and the deployer gets to be both suspect and detective.
"""
import os

TEXT = "Friday deploys: because Monday's standup needed a crime scene."


def main():
    # The brief caps the line at 140 characters.
    assert "\n" not in TEXT and len(TEXT) <= 140, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
