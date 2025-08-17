# Python OCR Example (main.py)
import pytesseract
from PIL import Image, ImageDraw, ImageFont
import os

def create_sample_image(filename):
    img = Image.new('RGB', (200, 60), color = (73, 109, 137))
    d = ImageDraw.Draw(img)
    d.text((10,10), "Hello OCR!", fill=(255,255,0))
    img.save(filename)
    print(f"Sample image saved as {filename}")

def ocr_image(filename):
    img = Image.open(filename)
    text = pytesseract.image_to_string(img)
    print(f"OCR result: {text}")

def main():
    sample = 'ocr_sample.png'
    if not os.path.exists(sample):
        create_sample_image(sample)
    ocr_image(sample)

if __name__ == "__main__":
    main()
