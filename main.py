"""Studio Product Photo Formula — make.fun entry.

Writes entry.txt containing a reusable studio product photo prompt
formula plus one worked example. The entry text is exactly 768
characters (including the single newline between the two lines, with
no trailing newline), within the 1-780 character gate.
"""

import os

# Entry text is fixed verbatim for the bounty gate; do not reformat.
ENTRY = (
    'FORMULA: "Studio product photo of [product], [color/material], centered on [background color] seamless backdrop, [angle: 45° hero / flat-lay / macro detail], shot on [85mm/100mm macro] lens at f/[8], softbox key light from [left/right] + white reflector opposite, gentle shadow beneath, crisp label text, true-to-life colors, subtle props: [1-2 props], premium e-commerce style, ultra-detailed, no hands, no watermark, no distortion --ar 4:5"\n'
    'EXAMPLE: "Studio product photo of a matte-black insulated bottle, centered on warm beige seamless backdrop, 45° hero angle, 85mm lens at f/8, softbox from left + reflector right, gentle shadow, crisp logo, true colors, one eucalyptus sprig beside it, premium e-commerce style, ultra-detailed, no hands, no watermark --ar 4:5"'
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
