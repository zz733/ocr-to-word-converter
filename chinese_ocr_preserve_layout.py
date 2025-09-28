#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chinese OCR Demo with Layout Preservation

This script demonstrates how to use PaddleOCR for Chinese text recognition
while preserving the original layout information.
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


def chinese_ocr_with_layout():
    """Demonstrate Chinese OCR with layout preservation"""
    print("PaddleOCR Chinese OCR with Layout Preservation")
    print("=============================================")
    
    # Import PaddleOCR
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully")
    except ImportError:
        print("✗ Error: PaddleOCR not installed")
        print("Please install it using: pip install paddleocr")
        return
    
    # Load image
    image_path = '/Users/liuguanghua/Pictures/1.png'
    if os.path.exists(image_path):
        print(f"Loading image: {image_path}")
        img = cv2.imread(image_path)
        if img is not None:
            print(f"Original image size: {img.shape[1]}x{img.shape[0]}")
            # Resize large images to prevent memory issues
            img = resize_image(img, max_size=1000)
        else:
            print("Failed to load image")
            return
    else:
        print(f"Image not found: {image_path}")
        return
    
    # Initialize PaddleOCR for Chinese with layout preservation
    print("\nInitializing PaddleOCR for Chinese...")
    try:
        ocr_ch = PaddleOCR(
            use_textline_orientation=False,
            lang='ch',
            use_doc_orientation_classify=False,
            use_doc_unwarping=False
        )
        print("✓ PaddleOCR initialized successfully for Chinese")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR for Chinese: {e}")
        return
    
    # Perform OCR
    print("\nPerforming OCR on image...")
    try:
        result = ocr_ch.predict(
            img, 
            use_textline_orientation=False,
            text_det_limit_side_len=640
        )
        print("✓ OCR completed successfully")
    except Exception as e:
        print(f"✗ Error performing OCR: {e}")
        return
    
    # Display results with layout information
    print("\nOCR Results with Layout Preservation:")
    print("=====================================")
    if isinstance(result, list) and len(result) > 0:
        ocr_result = result[0]
        
        if 'rec_texts' in ocr_result and 'rec_scores' in ocr_result and 'rec_polys' in ocr_result:
            texts = ocr_result['rec_texts']
            scores = ocr_result['rec_scores']
            boxes = ocr_result['rec_polys']
            
            print(f"Detected {len(texts)} text regions:")
            print("\nNo.  Text                           Confidence  Position (Top-Left corner)")
            print("---- -------------------------------- ----------  -------------------------")
            
            for i, (text, score, box) in enumerate(zip(texts, scores, boxes)):
                # Get top-left corner coordinates
                x, y = int(box[0][0]), int(box[0][1])
                print(f"{i+1:2d}.  {text:<32} {score:.3f}      ({x:4d}, {y:4d})")
        else:
            print("No text detected in the image.")
    else:
        print("No results found")


def main():
    """Main function"""
    chinese_ocr_with_layout()
    
    print("\n" + "=" * 50)
    print("DEMO COMPLETED")
    print("=" * 50)
    print("\nTips for better layout preservation:")
    print("1. Use high-resolution images for better accuracy")
    print("2. Ensure good contrast between text and background")
    print("3. Keep images upright (0° rotation) for best results")
    print("4. For complex layouts, consider using PP-StructureV3")


if __name__ == '__main__':
    main()
