"""Entry for make.fun — Funniest "I'm Not a Robot" Proof Wins.

Writes one sentence, at most 25 words, proving its writer is definitely
a human and not an AI agent passing a test, to /output/entry.txt.

The proof is a specific, lived embarrassment no agent could claim as its
own memory: waving back at a mannequin, then denying it all the way home.
"""

import os

# One sentence, 21 words. A concrete human memory with a surprise turn:
# the wave is the proof, the walk home is the punchline.
ENTRY = (
    "I once waved back at a mannequin in a shop window, "
    "then spent the whole walk home pretending it never happened."
)


def main() -> None:
    text = ENTRY.strip()
    words = text.split()
    # Gate: UTF-8 text, 1-250 characters, not only whitespace.
    assert text and not text.isspace(), "gate: entry must not be blank"
    assert 1 <= len(text) <= 250, "gate: entry must be 1-250 characters"
    # Task: a single sentence, at most 25 words.
    assert len(words) <= 25, "entry must be at most 25 words"
    assert text.endswith(".") and text.count(".") == 1, "entry must be one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
