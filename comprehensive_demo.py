#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Comprehensive PaddleOCR Demo

This script demonstrates various features of PaddleOCR including:
1. Basic OCR functionality
2. Different language support
3. Document structure analysis (if available)
"""

import cv2
import numpy as np
import os
import requests
from io import BytesIO
from PIL import Image


def create_multilingual_sample():
    """Create a sample image with multilingual text for testing"""
    # Create a white image
    img = np.ones((300, 800, 3), dtype=np.uint8) * 255
    
    # Add English text
    cv2.putText(img, 'English: Hello PaddleOCR!', (30, 60), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Add Chinese text (as placeholder - in practice, you'd use proper Chinese font)
    cv2.putText(img, 'Chinese: PaddleOCR', (30, 120), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Add numbers and symbols
    cv2.putText(img, 'Numbers: 123456789', (30, 180), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Add mixed text
    cv2.putText(img, 'Mixed: OCR2025!', (30, 240), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Save the image
    cv2.imwrite('multilingual_sample.jpg', img)
    print("Multilingual sample image created: multilingual_sample.jpg")
    return img


def download_sample_image(url, filename):
    """Download a sample image from URL"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        # Save image
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"Sample image downloaded: {filename}")
        return True
    except Exception as e:
        print(f"Failed to download image: {e}")
        return False


def basic_ocr_demo():
    """Demonstrate basic OCR functionality"""
    print("=" * 50)
    print("BASIC OCR DEMO")
    print("=" * 50)
    
    # Import PaddleOCR
    try:
        from paddleocr import PaddleOCR
        print("✓ PaddleOCR imported successfully")
    except ImportError:
        print("✗ Error: PaddleOCR not installed")
        return
    
    # Create or load sample image
    if not os.path.exists('multilingual_sample.jpg'):
        print("Creating sample image...")
        img = create_multilingual_sample()
    else:
        print("Loading existing sample image...")
        img = cv2.imread('multilingual_sample.jpg')
    
    # Initialize PaddleOCR for English
    print("\nInitializing PaddleOCR for English...")
    try:
        ocr_en = PaddleOCR(use_textline_orientation=True, lang='en')
        print("✓ PaddleOCR initialized successfully")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR: {e}")
        return
    
    # Perform OCR
    print("\nPerforming OCR on sample image...")
    try:
        result = ocr_en.predict(img, use_textline_orientation=True)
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


def multilingual_ocr_demo():
    """Demonstrate multilingual OCR functionality"""
    print("\n" + "=" * 50)
    print("MULTILINGUAL OCR DEMO")
    print("=" * 50)
    
    # Download a sample image for multilingual OCR
    sample_url = 'https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/general_ocr_002.png'
    sample_file = 'multilingual_demo.jpg'
    
    if not os.path.exists(sample_file):
        print("Downloading sample image...")
        if not download_sample_image(sample_url, sample_file):
            print("Failed to download sample image. Skipping demo.")
            return
    
    # Load image
    try:
        img = cv2.imread(sample_file)
        if img is None:
            print("Failed to load image. Skipping demo.")
            return
        print(f"✓ Loaded image: {sample_file}")
    except Exception as e:
        print(f"✗ Error loading image: {e}")
        return
    
    # Initialize PaddleOCR for multilingual support
    print("\nInitializing PaddleOCR for multilingual support...")
    try:
        ocr_multi = PaddleOCR(use_textline_orientation=False, lang='ch')
        print("✓ PaddleOCR initialized successfully")
    except Exception as e:
        print(f"✗ Error initializing PaddleOCR: {e}")
        return
    
    # Perform OCR
    print("\nPerforming multilingual OCR...")
    try:
        result = ocr_multi.predict(img)
        print("✓ Multilingual OCR completed successfully")
    except Exception as e:
        print(f"✗ Error performing multilingual OCR: {e}")
        return
    
    # Display results
    print("\nMultilingual OCR Results:")
    print("-" * 30)
    if isinstance(result, list) and len(result) > 0:
        ocr_result = result[0]
        
        if 'rec_texts' in ocr_result and 'rec_scores' in ocr_result:
            texts = ocr_result['rec_texts']
            scores = ocr_result['rec_scores']
            
            print(f"Detected {len(texts)} text boxes:")
            for i, (text, score) in enumerate(zip(texts, scores)):
                # Only show high confidence results
                if score > 0.5:
                    print(f"  {i+1}. '{text}' (confidence: {score:.3f})")
        else:
            print("No text detected in the image.")
    else:
        print("No results found")


def ppstructure_demo():
    """Demonstrate PP-Structure functionality (if available)"""
    print("\n" + "=" * 50)
    print("PP-STRUCTURE DEMO (Document Analysis)")
    print("=" * 50)
    
    try:
        from paddleocr import PPStructureV3
        print("✓ PP-Structure imported successfully")
        
        # Download a document image
        doc_url = 'https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/pp_structure_v3_demo.png'
        doc_file = 'document_demo.png'
        
        if not os.path.exists(doc_file):
            print("Downloading document sample image...")
            if not download_sample_image(doc_url, doc_file):
                print("Failed to download document sample. Skipping demo.")
                return
        
        # Load image
        try:
            img = cv2.imread(doc_file)
            if img is None:
                print("Failed to load document image. Skipping demo.")
                return
            print(f"✓ Loaded document image: {doc_file}")
        except Exception as e:
            print(f"✗ Error loading document image: {e}")
            return
        
        # Initialize PP-Structure
        print("\nInitializing PP-StructureV3...")
        try:
            structure_engine = PPStructureV3(use_doc_orientation_classify=False, use_doc_unwarping=False)
            print("✓ PP-StructureV3 initialized successfully")
        except Exception as e:
            print(f"✗ Error initializing PP-StructureV3: {e}")
            return
        
        # Perform document structure analysis
        print("\nPerforming document structure analysis...")
        try:
            result = structure_engine.predict(img)
            print("✓ Document structure analysis completed successfully")
        except Exception as e:
            print(f"✗ Error performing document structure analysis: {e}")
            return
        
        # Display results
        print("\nDocument Structure Results:")
        print("-" * 30)
        if isinstance(result, list) and len(result) > 0:
            print(f"Found {len(result)} document elements:")
            for i, element in enumerate(result):
                if isinstance(element, dict) and 'type' in element:
                    print(f"  {i+1}. Type: {element['type']}")
                    if 'text' in element:
                        print(f"     Text: {element['text'][:50]}{'...' if len(element['text']) > 50 else ''}")
                else:
                    print(f"  {i+1}. {element}")
        else:
            print("No document elements found")
            
    except ImportError:
        print("PP-Structure not available. Install with: pip install paddleocr[doc-parser]")
    except Exception as e:
        print(f"PP-Structure demo failed: {e}")


def main():
    """Main function"""
    print("PaddleOCR Comprehensive Demo")
    print("===========================")
    
    # Run demos
    basic_ocr_demo()
    multilingual_ocr_demo()
    ppstructure_demo()
    
    print("\n" + "=" * 50)
    print("DEMO COMPLETED")
    print("=" * 50)
    print("\nThank you for trying PaddleOCR!")
    print("For more information, visit: https://github.com/PaddlePaddle/PaddleOCR")


if __name__ == '__main__':
    main()
