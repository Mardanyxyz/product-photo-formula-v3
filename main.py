"""The Product Photo Prompt Formula v3: material-branch studio formula.

Writes one reusable fill-in prompt formula plus one filled example to
/output/entry.txt. The lighting decision branches on the product surface
(matte / gloss / glass) instead of forcing one fixed studio setup on
every product; the seller swaps only the product and its surface type.
"""

import os

ENTRY = (
    'Change only [PRODUCT] + [SURFACE: matte/gloss/glass]: '
    '"Studio e-commerce photo of [PRODUCT], centered three-quarter view, '
    '85mm, f/8, seamless pale-grey backdrop, soft contact shadow, fills '
    '80% of frame, premium catalog style. Light by surface: matte = '
    'softbox camera-left, white fill card right; gloss = two vertical '
    'strip lights for edge highlights; glass = backlit white panel, '
    'black cards both edges to outline shape. True colors, sharp label, '
    'no hands, props, added text or room reflections." '
    'Example (glass): "Studio e-commerce photo of an amber glass serum '
    'dropper bottle, centered three-quarter view, 85mm, f/8, seamless '
    'pale-grey backdrop, soft contact shadow, fills 80% of frame, '
    'backlit white panel, black cards both edges, sharp label, no hands '
    'or props."'
)


def validate(text: str) -> None:
    # Competition gate: UTF-8 text of 1-780 characters, under 120 words,
    # template placeholders present and a filled example attached.
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    assert "[PRODUCT]" in text and "[SURFACE" in text
    assert "Example (glass):" in text
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
