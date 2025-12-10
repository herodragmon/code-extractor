# extractor/preprocess.py
from __future__ import annotations

from pathlib import Path

import cv2
import numpy as np


def preprocess(image_path: str | Path) -> np.ndarray:
    """
    Read image from disk and return a high-contrast binary image
    that works better for OCR.
    """
    image_path = str(image_path)
    img = cv2.imread(image_path)

    if img is None:
        raise ValueError(f"Could not read image: {image_path}")

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # If background is dark (like a terminal), invert
    if gray.mean() < 127:
        gray = cv2.bitwise_not(gray)

    # Upscale a bit so tesseract can see details better
    scale = 2.0
    gray = cv2.resize(
        gray,
        None,
        fx=scale,
        fy=scale,
        interpolation=cv2.INTER_CUBIC,
    )

    # Binarize with Otsu
    _, thresh = cv2.threshold(
        gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    return thresh


