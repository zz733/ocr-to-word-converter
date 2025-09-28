#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Stable Chinese OCR Demo

This script demonstrates how to use PaddleOCR for Chinese text recognition
with better error handling and stability.
"""

import cv2
import numpy as np
import os


def check_image_file(filepath):
    """Check if image file exists and is valid"""
    if not os.path.exists(filepath):
        print(f"Image file not found: {filepath}")
        return False
    
    # Try to read the image
    img = cv2.imread(filepath)
    if img is None:
        print(f"Failed to load image: {filepath}")
        return False
    
    print(f"Image loaded successfully: {filepath}")
    print(f"Image shape: {img.shape}")
    return True


def resize_image(img, max_size=1000):
    """Resize image to reduce memory usage"""
    h, w = img.shape[:2]
    if max(h, w) > max_size:
        ratio = max_size / max(h, w)
        new_h, new_w = int(h * ratio), int(w * ratio)
        img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        print(f"Image resized from {w}x{h} to {new_w}x{new_h}")
    return img


def create_sample_image():
    """Create a simple sample image for testing"""
    # Create a white image
    img = np.ones((200, 500, 3), dtype=np.uint8) * 255
    
    # Add some text
    cv2.putText(img, 'Hello PaddleOCR!', (30, 70), 
               cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 0), 2)
    cv2.putText(img, 'Test OCR functionality.', (30, 120), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    cv2.putText(img, 'OCR 2025!', (30, 170), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Save the image
    cv2.imwrite('stable_sample.jpg', img)
    print("Sample image created: stable_sample.jpg")
    return img


def safe_chinese_ocr_demo():
    """Demonstrate Chinese OCR with better error handling"""
    print("PaddleOCR Stable Chinese OCR Demo")
    print("================================")
    
    # Import PaddleOCR
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully")
    except ImportError:
        print("✗ Error: PaddleOCR not installed")
        print("Please install it using: pip install paddleocr")
        return False
    except Exception as e:
        print(f"✗ Error importing PaddleOCR: {e}")
        return False
    
    # Check image file
    image_path = '/Users/liuguanghua/Pictures/1.png'
    if not check_image_file(image_path):
        print("Using sample image instead...")
        if not os.path.exists('stable_sample.jpg'):
            img = create_sample_image()
        else:
            img = cv2.imread('stable_sample.jpg')
            if img is None:
                img = create_sample_image()
    else:
        print(f"Loading image: {image_path}")
        img = cv2.imread(image_path)
        if img is None:
            print("Failed to load image, using sample image instead...")
            img = create_sample_image()
        else:
            # Resize large images to prevent memory issues
            img = resize_image(img, max_size=1000)
    
    # Initialize PaddleOCR for Chinese
    print("\nInitializing PaddleOCR for Chinese...")
    try:
        # Use minimal configuration to avoid memory issues
        ocr_ch = PaddleOCR(
            use_textline_orientation=False,  # Disable orientation classification to reduce memory usage
            lang='ch',
            use_doc_orientation_classify=False,  # Disable document orientation classification
            use_doc_unwarping=False  # Disable document unwarping
        )
        print("✓ PaddleOCR initialized successfully for Chinese")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR for Chinese: {e}")
        print("\nTrying with English as fallback...")
        try:
            ocr_ch = PaddleOCR(
                use_textline_orientation=False,
                lang='en',
                use_doc_orientation_classify=False,
                use_doc_unwarping=False
            )
            print("✓ PaddleOCR initialized successfully for English")
        except Exception as e2:
            print(f"✗ Error initializing PaddleOCR for English: {e2}")
            return False
    
    # Perform OCR with error handling
    print("\nPerforming OCR on sample image...")
    try:
        # Add timeout and memory optimization
        result = ocr_ch.predict(
            img, 
            use_textline_orientation=False,
            text_det_limit_side_len=640,  # Limit image size to reduce memory usage
            text_det_box_thresh=0.5,      # Lower threshold to reduce processing
            text_rec_score_thresh=0.1     # Lower threshold for recognition
        )
        print("✓ OCR completed successfully")
    except Exception as e:
        print(f"✗ Error performing OCR: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    # Display results
    print("\nOCR Results:")
    print("-" * 30)
    try:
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
                print(f"Available keys in result: {list(ocr_result.keys())}")
        else:
            print("No results found")
    except Exception as e:
        print(f"Error processing results: {e}")
        return False
    
    return True

def main():
    """Main function"""
    try:
        success = safe_chinese_ocr_demo()
        if success:
            print("\nDemo completed successfully!")
        else:
            print("\nDemo failed. Please check the error messages above.")
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        import traceback
        traceback.print_exc()
    
    print("\nTroubleshooting tips:")
    print("1. Make sure your image file exists and is not corrupted")
    print("2. Try using a smaller image to reduce memory usage")
    print("3. Disable advanced features like orientation classification")
    print("4. Check if you have enough RAM available")
    print("5. Try reinstalling PaddleOCR: pip uninstall paddleocr && pip install paddleocr")


if __name__ == '__main__':
    main()
