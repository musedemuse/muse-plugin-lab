# De-AI Image Filter — make AI product photos look printed, not generated (Experiment 05, India edition)

Selling on WhatsApp, Instagram, or Meesho with AI-made product posters? The
glossy glow and over-detailed texture scream "AI image" before anyone reads
the price.

This script does not regenerate the image. It post-processes it: quantizes
colors down to a flat, poster-like palette, pulls saturation back, and adds
film grain, so the result looks closer to print than to a render.

## Use

```bash
pip install pillow numpy
python3 deai.py input.jpg output.jpg
# poster-leaning settings from our test:
python3 deai.py input.jpg output.jpg --colors 24 --grain 4 --saturation 0.78
```

## Measured (one 1500x500 generated image, 2026-12-15; re-run 2026-12-16)

| Settings | Output size | Look |
|---|---:|---|
| Input | 243,678 B | strong AI glow |
| Default (48 colors, grain 10, saturation 0.88) | 400,445 B | glow remains |
| Poster (24 colors, grain 4, saturation 0.78) | 320,168 B | flat, print-like texture |

Grain makes files bigger, not smaller. This is a texture conversion, not
compression. The test image itself is not in this repo; try it on your own
product poster and compare side by side.

Japanese version: [README.md](README.md)
