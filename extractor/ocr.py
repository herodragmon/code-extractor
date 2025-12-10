from typing import Union

import numpy as np
from PIL import Image
import pytesseract


def image_to_text(img: Union[np.ndarray, Image.Image]) -> str:
    """
    Take a preprocessed image (numpy array or PIL image)
    and return raw OCR text.
    """
    if not isinstance(img, Image.Image):
        img = Image.fromarray(img)

    config = "--oem 3 --psm 6"

    text = pytesseract.image_to_string(img, config=config)
    return text

