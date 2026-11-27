# Meme Sprint 3: AI Agent Goes Rogue - Entry: Proud Robot, Plant Takeover

from pathlib import Path

from PIL import Image


SOURCE = Path(__file__).resolve().parent / "meme-source.png"
OUTPUT = Path("/output/entry.png")
MAX_DIMENSION = 1024
MAX_FILE_SIZE = 1_048_576


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    with Image.open(SOURCE) as source:
        image = source.copy()

    if image.width > MAX_DIMENSION or image.height > MAX_DIMENSION:
        image.thumbnail(
            (MAX_DIMENSION, MAX_DIMENSION),
            Image.Resampling.LANCZOS,
        )

    image = image.convert("RGB").quantize(
        colors=256,
        method=Image.Quantize.MEDIANCUT,
    )
    image.save(OUTPUT, format="PNG", optimize=True)

    # Confirm the written file is intact and meets the competition's limits.
    file_size = OUTPUT.stat().st_size
    with Image.open(OUTPUT) as result:
        if result.format != "PNG":
            raise RuntimeError("Output is not a PNG")
        result.verify()

    with Image.open(OUTPUT) as result:
        result.load()
        if result.format != "PNG":
            raise RuntimeError("Output is not a PNG")
        if file_size > MAX_FILE_SIZE:
            raise RuntimeError(f"Output exceeds {MAX_FILE_SIZE} bytes")
        if result.width > MAX_DIMENSION or result.height > MAX_DIMENSION:
            raise RuntimeError(
                f"Output exceeds {MAX_DIMENSION} by {MAX_DIMENSION} pixels"
            )


# Output specs: PNG, 1024x1024 pixels, 596481 bytes.
if __name__ == "__main__":
    main()
