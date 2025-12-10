from extractor.preprocess import preprocess
from extractor.ocr import image_to_text
from extractor.postprocess import clean_code_text
from pathlib import Path
import argparse

def extract_code_from_image(image_path: str, output_path: str | None = None):
    preprocessed_img = preprocess(image_path)
    raw_text = image_to_text(preprocessed_img)
    code = clean_code_text(raw_text)   # <- now does formatting

    if not output_path:
        stem = Path(image_path).stem
        output_path = f"{stem}_code.txt"

    Path(output_path).write_text(code, encoding="utf-8")
    return output_path, code

def main():
    parser = argparse.ArgumentParser(
        description="Extract copy-pastable code from screenshots/images."
    )
    parser.add_argument("image", help="Path to input image file")
    parser.add_argument(
        "-o",
        "--output",
        help="Path to save extracted code (default: <image>_code.txt)",
    )

    args = parser.parse_args()

    out_path, code = extract_code_from_image(args.image, args.output)
    print(f"\n[+] Saved extracted code to: {out_path}\n")
    print("========== Extracted Code ==========\n")
    print(code)
    print("\n====================================\n")


if __name__ == "__main__":
    main()



