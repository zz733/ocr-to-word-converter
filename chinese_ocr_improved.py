#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Improved Chinese OCR Demo

This script demonstrates how to use PaddleOCR for Chinese text recognition
with proper Chinese font support.
"""

import cv2
import numpy as np
import os
from PIL import Image, ImageDraw, ImageFont
import platform


def find_chinese_font():
    """Find a suitable Chinese font on the system"""
    system = platform.system()
    
    # Common font paths for different systems
    font_paths = []
    
    if system == "Windows":
        font_paths = [
            "C:/Windows/Fonts/simhei.ttf",
            "C:/Windows/Fonts/simsun.ttc",
            "C:/Windows/Fonts/msyh.ttc"
        ]
    elif system == "Darwin":  # macOS
        font_paths = [
            "/System/Library/Fonts/PingFang.ttc",
            "/System/Library/Fonts/Helvetica.ttc",
            "/Library/Fonts/Arial Unicode.ttf"
        ]
    else:  # Linux and others
        font_paths = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
            "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
        ]
    
    # Try to find a font that exists
    for font_path in font_paths:
        if os.path.exists(font_path):
            return font_path
    
    # Return None if no font found
    return None


def create_chinese_sample():
    """Create a sample image with Chinese text for testing"""
    # Create a white image using PIL for better Chinese text support
    img = Image.new('RGB', (600, 300), color=(255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Try to find a Chinese font
    font_path = find_chinese_font()
    
    if font_path:
        try:
            font_large = ImageFont.truetype(font_path, 36)
            font_medium = ImageFont.truetype(font_path, 30)
            print(f"Using Chinese font: {font_path}")
        except Exception as e:
            print(f"Error loading font {font_path}: {e}")
            font_large = ImageFont.load_default()
            font_medium = ImageFont.load_default()
    else:
        print("No Chinese font found, using default font")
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
    cv2.imwrite('chinese_sample_improved.jpg', img_cv)
    print("Improved Chinese sample image created: chinese_sample_improved.jpg")
    return img_cv


def chinese_ocr_demo():
    """Demonstrate Chinese OCR functionality"""
    print("PaddleOCR Improved Chinese OCR Demo")
    print("===================================")
    
    # Import PaddleOCR
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully")
    except ImportError:
        print("✗ Error: PaddleOCR not installed")
        print("Please install it using: pip install paddleocr")
        return
    
    # Create or load sample image
    if not os.path.exists('chinese_sample_improved.jpg'):
        print("Creating sample Chinese image with proper font support...")
        img = create_chinese_sample()
    else:
        print("Loading existing sample image...")
        img = cv2.imread('chinese_sample_improved.jpg')
    
    # Initialize PaddleOCR for Chinese
    print("\nInitializing PaddleOCR for Chinese...")
    try:
        # Use 'ch' for Chinese language
        ocr_ch = PaddleOCR(use_textline_orientation=True, lang='ch')
        print("✓ PaddleOCR initialized successfully for Chinese")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR for Chinese: {e}")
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


def test_with_real_chinese_image():
    """Test with a real Chinese image if available"""
    print("\nTesting with real Chinese image...")
    
    # You can replace this with the path to your Chinese image
    chinese_image_path = "/Users/liuguanghua/Pictures/1.png"  # 修改为您的中文图片路径
    
    if os.path.exists(chinese_image_path):
        print(f"Loading Chinese image: {chinese_image_path}")
        img = cv2.imread(chinese_image_path)
        
        if img is not None:
            try:
                from paddleocr import PaddleOCR
                ocr_ch = PaddleOCR(use_textline_orientation=True, lang='ch')
                
                result = ocr_ch.predict(img, use_textline_orientation=True)
                
                print("\nReal Image OCR Results:")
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
            except Exception as e:
                print(f"Error processing real image: {e}")
        else:
            print("Failed to load image")
    else:
        print(f"Chinese image not found at: {chinese_image_path}")
        print("Please replace the path with your Chinese image path")


def main():
    """Main function"""
    chinese_ocr_demo()
    test_with_real_chinese_image()
    
    print("\nDemo completed!")
    print("\nTips for better Chinese OCR results:")
    print("1. Use lang='ch' for simplified Chinese recognition")
    print("2. Ensure your images have clear, high-contrast Chinese text")
    print("3. Use images with resolution of at least 300 DPI for best results")
    print("4. Avoid images with complex backgrounds or poor lighting")
    print("5. For traditional Chinese, use lang='chinese_cht'")


if __name__ == '__main__':
    main()
