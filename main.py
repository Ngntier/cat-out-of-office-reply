import os
from pathlib import Path


# The household's highest authority has reviewed your message.
def fridge_top_dispatch():
    verdict = (
        "Your email was received and found unworthy of a reply. "
        "My human returns Monday; until then, all urgent matters "
        "will be stared at from the top of the fridge."
    )
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(verdict + "\n", encoding="utf-8")


if __name__ == "__main__":
    fridge_top_dispatch()
