# agent/ocr/extractor.py

from paddleocr import PaddleOCR

ocr_model = PaddleOCR(use_angle_cls=True, lang='en')

def extract_text_from_image(image):
    results = ocr_model.ocr(image, cls=True)
    extracted = []
    for line in results[0]:
        text = line[1][0]
        confidence = line[1][1]
        if confidence > 0.6:
            extracted.append(text)
    return extracted
