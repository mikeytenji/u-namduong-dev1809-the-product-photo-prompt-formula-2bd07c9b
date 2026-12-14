import os

# The Product Photo Prompt Formula (make.fun entry).
# Design: five labelled slots with locked default values, so a seller swaps
# only the [PRODUCT] placeholder and rewrites nothing else. The filled
# example mirrors the same slot order on one specific small product.
LINES = [
    "Template (swap only [PRODUCT]): Photorealistic studio e-commerce photo of one [PRODUCT].",
    "Angle: centered hero, 80% of square frame, slight 3/4 view at product height.",
    "Lighting: large softbox upper-left at 45 degrees, fill card right, faint rim light, soft shadow beneath.",
    "Background: seamless matte-white sweep, no horizon.",
    "Lens: 85mm, f/8, sharp throughout, true color, label legible.",
    "Style: clean premium catalog, no hands, props, extra text, distortion, harsh reflections.",
    "Example: upright amber glass serum dropper bottle, centered hero, 80% of square frame, slight 3/4 view; large softbox upper-left, fill card right, faint rim, soft shadow; seamless matte-white sweep; 85mm, f/8, sharp, true amber color, label legible; clean catalog, no hands/props/text/reflections.",
]
ENTRY = chr(10).join(LINES)


def output_path():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out_dir):
        out_dir = os.path.join(bot_dir, out_dir)
    return os.path.join(out_dir, "entry.txt")


def main():
    # Gate self-check: 1-780 characters, under 120 words, all five slots.
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert len(ENTRY.split()) < 120, len(ENTRY.split())
    for slot in ("Angle:", "Lighting:", "Background:", "Lens:", "Style:", "Example:"):
        assert slot in ENTRY, slot
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
