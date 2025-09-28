# PaddleOCR Demo Files

This directory contains several demo files to showcase the capabilities of PaddleOCR.

## Demo Files

### 1. simple_demo.py
A basic demo showing how to use PaddleOCR for text detection and recognition.

**Usage:**
```bash
python3 simple_demo.py
```

### 2. final_demo.py
A refined version of the demo with better error handling and output formatting.

**Usage:**
```bash
python3 final_demo.py
```

### 3. comprehensive_demo.py
A more comprehensive demo showcasing multiple features of PaddleOCR including:
- Basic OCR functionality
- Multilingual support
- Document structure analysis (if available)

**Usage:**
```bash
python3 comprehensive_demo.py
```

## Requirements

To run these demos, you need to have PaddleOCR installed:

```bash
pip install paddleocr
```

For full functionality including document structure analysis:

```bash
pip install "paddleocr[all]"
```

## What to Expect

When you run the demos, they will:
1. Create a sample image with text (if one doesn't already exist)
2. Initialize the PaddleOCR engine
3. Perform OCR on the sample image
4. Display the detected text and confidence scores

## Sample Output

```
Detected 3 text boxes:
  1. Text: 'Hello PaddleOCR!' (Confidence: 0.983)
  2. Text: 'This is a demo.' (Confidence: 0.976)
  3. Text: 'Test OCR functionality.' (Confidence: 0.994)
```

## Learn More

For more information about PaddleOCR, visit:
- [PaddleOCR GitHub Repository](https://github.com/PaddlePaddle/PaddleOCR)
- [Official Documentation](https://paddlepaddle.github.io/PaddleOCR/)
