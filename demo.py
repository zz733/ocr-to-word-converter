#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PaddleOCR Demo

This script demonstrates how to use PaddleOCR for text detection and recognition.
"""

import cv2
import numpy as np
from paddleocr import PaddleOCR, draw_ocr
from PIL import Image
import matplotlib.pyplot as plt
import os


def create_sample_image():
    """Create a sample image with text for testing"""
    # Create a white image
    img = np.ones((300, 600, 3), dtype=np.uint8) * 255
    
    # Add some text
    cv2.putText(img, 'Hello PaddleOCR!', (50, 100), 
               cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 2)
    cv2.putText(img, 'This is a demo.', (50, 150), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    cv2.putText(img, 'Test OCR functionality.', (50, 200), 
               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)
    
    # Save the image
    cv2.imwrite('sample_image.jpg', img)
    return img


def demo_ocr():
    """Demonstrate PaddleOCR functionality"""
    print("PaddleOCR Demo")
    print("==============")
    
    # Create sample image if it doesn't exist
    if not os.path.exists('sample_image.jpg'):
        print("Creating sample image...")
        img = create_sample_image()
    else:
        print("Loading existing sample image...")
        img = cv2.imread('sample_image.jpg')
    
    # Initialize PaddleOCR
    print("Initializing PaddleOCR...")
    ocr = PaddleOCR(
        use_angle_cls=True, 
        lang='en',
        use_doc_orientation_classify=False,
        use_doc_unwarping=False,
        use_textline_orientation=False
    )
    
    # Perform OCR
    print("Performing OCR...")
    result = ocr.ocr(img, cls=True)
    
    # Print results
    print("\nOCR Results:")
    print("-------------")
    for idx, res in enumerate(result):
        for line in res:
            print(f"Text: {line[1][0]}, Confidence: {line[1][1]:.3f}")
    
    # Visualize results
    print("\nGenerating visualization...")
    result = result[0]
    boxes = [line[0] for line in result]
    txts = [line[1][0] for line in result]
    scores = [line[1][1] for line in result]
    
    # Convert BGR to RGB for visualization
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    im_show = draw_ocr(img_rgb, boxes, txts, scores, font_path='./doc/fonts/simfang.ttf')
    
    # Save result
    cv2.imwrite('result.jpg', im_show)
    print("Result saved as 'result.jpg'")
    
    # Try with a real image URL if available
    print("\nTrying with an online image...")
    try:
        import requests
        from io import BytesIO
        
        # Use a sample image URL
        url = 'https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/general_ocr_002.png'
        response = requests.get(url)
        online_img = np.array(Image.open(BytesIO(response.content)))
        
        # Perform OCR on online image
        result_online = ocr.ocr(online_img, cls=True)
        
        print("\nOnline Image OCR Results:")
        print("-------------------------")
        for idx, res in enumerate(result_online):
            for line in res:
                print(f"Text: {line[1][0]}, Confidence: {line[1][1]:.3f}")
        
        print("\nDemo completed successfully!")
        
    except Exception as e:
        print(f"Could not process online image: {e}")
        print("\nDemo completed successfully with local image!")


def demo_ppstructure():
    """Demonstrate PP-Structure functionality for document parsing"""
    print("\n\nPP-Structure Demo")
    print("==================")
    
    try:
        from paddleocr import PPStructureV3
        
        # Initialize PP-Structure
        print("Initializing PP-StructureV3...")
        table_engine = PPStructureV3(
            use_doc_orientation_classify=False,
            use_doc_unwarping=False
        )
        
        # Try with online image
        import requests
        from io import BytesIO
        
        url = 'https://paddle-model-ecology.bj.bcebos.com/paddlex/imgs/demo_image/pp_structure_v3_demo.png'
        response = requests.get(url)
        table_img = np.array(Image.open(BytesIO(response.content)))
        
        # Perform document structure analysis
        print("Performing document structure analysis...")
        result = table_engine(table_img)
        
        print("\nDocument Structure Results:")
        print("---------------------------")
        for line in result:
            print(line)
            
        print("\nPP-Structure demo completed!")
        
    except Exception as e:
        print(f"PP-Structure demo failed: {e}")
        print("This may be due to missing dependencies or models.")


def main():
    """Main function"""
    demo_ocr()
    demo_ppstructure()


if __name__ == '__main__':
    main()
