#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chinese OCR Demo

This script demonstrates how to use PaddleOCR for Chinese text recognition.
"""

import cv2
import numpy as np
import os
from PIL import Image, ImageDraw, ImageFont


def create_chinese_sample():
    """Create a sample image with Chinese text for testing"""
    # Create a white image using PIL for better Chinese text support
    img = Image.new('RGB', (600, 300), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Try to use a Chinese font, fallback to default if not available
    try:
        # You may need to adjust the font path based on your system
        # Common paths for Chinese fonts:
        # Windows: "C:/Windows/Fonts/simhei.ttf"
        # macOS: "/System/Library/Fonts/PingFang.ttc"
        # Linux: "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        font_large = ImageFont.truetype("simhei.ttf", 36)
        font_medium = ImageFont.truetype("simhei.ttf", 30)
    except:
        # Fallback to default font
        font_large = ImageFont.load_default()
        font_medium = ImageFont.load_default()
    
    # Add English text
    draw.text((30, 40), 'Hello PaddleOCR!', fill=(0, 0, 0), font=font_large)
    
    # Add Chinese text
    draw.text((30, 100), '中文识别测试!', fill=(0, 0, 0), font=font_large)
    
    # Add mixed text
    draw.text((30, 160), 'Chinese OCR 2025!', fill=(0, 0, 0), font=font_medium)
    
    # Convert PIL image to OpenCV format
    img_cv = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
    
    # Save the image
    cv2.imwrite('chinese_sample.jpg', img_cv)
    print("Chinese sample image created: chinese_sample.jpg")
    return img_cv


def chinese_ocr_demo():
    """Demonstrate Chinese OCR functionality"""
    print("PaddleOCR Chinese OCR Demo")
    
    # Import PaddleOCR
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully")
    except ImportError:
        print("✗ Error: PaddleOCR not installed")
        print("Please install it using: pip install paddleocr")
        return
    
    # Create or load sample image
    if not os.path.exists('chinese_sample.jpg'):
        print("Creating sample Chinese image...")
        img = create_chinese_sample()
    else:
        print("Loading existing sample image...")
        # If you have a Chinese image, replace this path
        img = cv2.imread('/Users/liuguanghua/Pictures/1.png')
    
    # Initialize PaddleOCR for Chinese
    print("\nInitializing PaddleOCR for Chinese...")
    try:
        # Use 'ch' for Chinese language
        ocr_ch = PaddleOCR(use_textline_orientation=True, lang='ch')
        print("✓ PaddleOCR initialized successfully for Chinese")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR for Chinese: {e}")
        print("\nTrying with English as fallback...")
        try:
            ocr_ch = PaddleOCR(use_textline_orientation=True, lang='en')
            print("✓ PaddleOCR initialized successfully for English")
        except Exception as e2:
            print(f"✗ Error initializing PaddleOCR for English: {e2}")
            return
    
    # Perform OCR
    print("\nPerforming OCR on sample image...")
    try:
        result = ocr_ch.predict(img, use_textline_orientation=True)
        print("✓ OCR completed successfully")
    except Exception as e:
        print(f"✗ Error performing OCR: {e}")
        return
    
    # Display results
    print("\nOCR Results:")
    print("-" * 30)
    if isinstance(result, list) and len(result) > 0:
        ocr_result = result[0]
        
        if 'rec_texts' in ocr_result and 'rec_scores' in ocr_result:
            texts = ocr_result['rec_texts']
            scores = ocr_result['rec_scores']
            
            print(f"Detected {len(texts)} text boxes:")
            for i, (text, score) in enumerate(zip(texts, scores)):
                print(f"  {i+1}. '{text}' (confidence: {score:.3f})")
        else:
            print("No text detected in the image.")
    else:
        print("No results found")


def main():
    """Main function"""
    chinese_ocr_demo()
    
    print("\nDemo completed!")
    print("\nTips for Chinese OCR:")
    print("1. Use lang='ch' for simplified Chinese")
    print("2. Use lang='chinese_cht' for traditional Chinese")
    print("3. For best results with Chinese text, use images with clear, high-quality Chinese fonts")
    print("4. Make sure you have good lighting and contrast in your images")


if __name__ == '__main__':
    main()
