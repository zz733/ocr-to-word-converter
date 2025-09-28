#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final Chinese OCR Demo

This script demonstrates how to use PaddleOCR for Chinese text recognition
with the same layout as the original output.
"""

import cv2
import numpy as np
import os


def resize_image(img, max_size=1000):
    """Resize image to reduce memory usage while preserving aspect ratio"""
    h, w = img.shape[:2]
    if max(h, w) > max_size:
        ratio = max_size / max(h, w)
        new_h, new_w = int(h * ratio), int(w * ratio)
        img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        print(f"Image resized from {w}x{h} to {new_w}x{new_h}")
    return img


def final_chinese_ocr():
    """Final Chinese OCR demonstration with original layout"""
    print("PaddleOCR Final Demo")
    print("====================")
    
    # Import PaddleOCR
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully!")
    except ImportError:
        print("✗ Error: PaddleOCR not installed. Please install it using:")
        print("  pip install paddleocr")
        return
    
    # Load image
    image_path = '/Users/liuguanghua/Pictures/1.png'
    if os.path.exists(image_path):
        print(f"Loading image: {image_path}")
        img = cv2.imread(image_path)
        if img is not None:
            print(f"Original size: {img.shape[1]}x{img.shape[0]}")
            # Resize large images to prevent memory issues
            img = resize_image(img, max_size=1000)
        else:
            print("Failed to load image")
            return
    else:
        print(f"Image not found: {image_path}")
        return
    
    # Initialize PaddleOCR
    print("Initializing PaddleOCR...")
    try:
        ocr = PaddleOCR(use_textline_orientation=False, lang='ch')
        print("✓ PaddleOCR initialized successfully!")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR: {e}")
        return
    
    # Perform OCR
    print("Performing OCR...")
    try:
        result = ocr.predict(img, use_textline_orientation=False)
        print("✓ OCR completed successfully!")
    except Exception as e:
        print(f"✗ Error performing OCR: {e}")
        return
    
    # Print results in the same format as original
    print("\nOCR Results:")
    print("-------------")
    
    # Extract text and confidence scores from the result
    if isinstance(result, list) and len(result) > 0:
        # Get the first result (assuming single image)
        ocr_result = result[0]
        
        # Extract detected texts and scores
        if 'rec_texts' in ocr_result and 'rec_scores' in ocr_result:
            texts = ocr_result['rec_texts']
            scores = ocr_result['rec_scores']
            
            print(f"Detected {len(texts)} text boxes:")
            for i, (text, score) in enumerate(zip(texts, scores)):
                print(f"  {i+1}. Text: '{text}' (Confidence: {score:.3f})")
        else:
            print("No text detected in the image.")
    else:
        print("No results found")
    
    print("\nDemo completed successfully!")


def main():
    """Main function"""
    final_chinese_ocr()


if __name__ == '__main__':
    main()
