I apologize that the previous formatting wasn't pasting correctly for you\! This is often due to how different text editors and platforms handle invisible characters or certain markdown elements.

Here is the entire README content again, using the **most standard and simplified Markdown structure** to maximize compatibility. I've removed most of the emojis and used standard double hash marks (`##`) and single asterisks (`*`) for absolute clarity.

Please try copying the text from the code block below:

````markdown
# Code Extractor From Screenshots

This project extracts **code from screenshots** and outputs **clean, formatted, copy-pastable source code**.
It uses **OpenCV** for preprocessing, **Tesseract OCR** for text extraction, and a simple Python formatter to restore indentation and structure.

---

## How It Works



### 1. Preprocessing (OpenCV)
The image is cleaned to make characters easier to read:
* convert to grayscale
* increase contrast
* remove noise
* resize (upscale)
* apply thresholding

This significantly improves OCR accuracy.

---

### 2. OCR (Tesseract)
The preprocessed image is passed to **pytesseract**, which reads the characters and returns raw text.

---

### 3. Post-Processing & Formatting
After OCR, the tool:
* removes stray or incorrect characters
* normalizes spaces
* restores indentation
* adds blank lines before `def` and `class` blocks
* formats the output to look like real Python code

---

## Example

### Input Screenshot (Python code)

```python
def walk_dog():
print("You finish walking the dog")
def take_out_trash():
print("You take out the trash")
````

### Extracted & Auto-Formatted Output

```python
def walk_dog():
    print("You finish walking the dog")

def take_out_trash():
    print("You take out the trash")
```

-----

## Usage

Run the tool from the terminal:

```bash
python cli.py screenshot.png
```

The extracted and formatted code will be saved as:

```
screenshot_code.txt
```

### Installation

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Install Tesseract OCR:

#### Linux

```bash
sudo apt install tesseract-ocr
```

#### macOS

```bash
brew install tesseract
```

## Purpose

This tool helps convert screenshot-based code from:

  * lecture slides
  * PDFs
  * online tutorials
  * shared screenshots

into clean, editable code without re-typing.

## Features

  * OCR optimized for code
  * Automatic preprocessing
  * Auto-formatting for Python
  * Command-line interface
  * Saves results as `.txt`

## Future Improvements

  * Better language detection
  * Support for multiple programming languages
  * Smarter AI-based OCR correction
  * Simple GUI version


