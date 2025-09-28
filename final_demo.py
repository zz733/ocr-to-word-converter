#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Final PaddleOCR Demo

This is a simplified demo to showcase PaddleOCR functionality.
"""

import cv2
import numpy as np
import os


def create_sample_image():
    """Create a sample image with text for testing"""
    # Create a white image
    img = np.ones((200, 500, 3), dtype=np.uint8) * 255
    
    # Add some text
    cv2.putText(img, 'Hello PaddleOCR!', (30, 70), 
               cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 2)
    cv2.putText(img, 'This is a demo.', (30, 120), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    cv2.putText(img, 'Test OCR functionality.', (30, 170), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Save the image
    cv2.imwrite('sample_image.jpg', img)
    print("Sample image created: sample_image.jpg")
    return img


def main():
    """Main function"""
    print("PaddleOCR Final Demo")
    print("====================")
    
    # Check if PaddleOCR is installed
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully!")
    except ImportError:
        print("✗ Error: PaddleOCR not installed. Please install it using:")
        print("  pip install paddleocr")
        return
    
    # Create sample image if it doesn't exist
    if not os.path.exists('sample_image.jpg'):
        print("Creating sample image...")
        img = create_sample_image()
    else:
        print("Loading existing sample image...")
        img = cv2.imread('/Users/liuguanghua/Pictures/1.png')
    
    # Initialize PaddleOCR
    print("Initializing PaddleOCR...")
    try:
        ocr = PaddleOCR(use_textline_orientation=True, lang='ch')
        print("✓ PaddleOCR initialized successfully!")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR: {e}")
        return
    
    # Perform OCR
    print("Performing OCR...")
    try:
        result = ocr.predict(img, use_textline_orientation=True)
        print("✓ OCR completed successfully!")
    except Exception as e:
        print(f"✗ Error performing OCR: {e}")
        return
    
    # Print results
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
    print("\nThank you for trying PaddleOCR!")
    print("For more information, visit: https://github.com/PaddlePaddle/PaddleOCR")


if __name__ == '__main__':
    main()
