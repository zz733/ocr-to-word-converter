#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PaddleOCR HTTP服务 (FastAPI版本)

将PaddleOCR部署为HTTP服务，供Java等其他语言调用
"""

from fastapi import FastAPI, File, UploadFile, Form
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import cv2
import numpy as np
import base64
import io
from paddleocr import PaddleOCR
import uvicorn


class OCRRequest(BaseModel):
    image_base64: str


class OCRResponse(BaseModel):
    success: bool
    results: list = []
    count: int = 0
    error: str = None


def resize_image(img, max_size=1000):
    """Resize image to reduce memory usage while preserving aspect ratio"""
    h, w = img.shape[:2]
    if max(h, w) > max_size:
        ratio = max_size / max(h, w)
        new_h, new_w = int(h * ratio), int(w * ratio)
        img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        return img, ratio
    return img, 1.0


# 初始化PaddleOCR
print("初始化PaddleOCR...")
ocr = PaddleOCR(use_textline_orientation=False, lang='ch')
print("PaddleOCR初始化完成!")

# 初始化FastAPI应用
app = FastAPI(
    title="PaddleOCR Service",
    description="PaddleOCR HTTP API service for OCR recognition",
    version="1.0.0"
)


@app.post("/ocr", response_model=OCRResponse)
async def ocr_api(
    image: UploadFile = File(None),
    image_base64: str = Form(None)
):
    """OCR API端点"""
    try:
        # 检查是否有文件上传
        if image:
            # 处理上传的文件
            contents = await image.read()
            npimg = np.frombuffer(contents, np.uint8)
            img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
        elif image_base64:
            # 处理Base64编码的图像
            image_data = base64.b64decode(image_base64)
            npimg = np.frombuffer(image_data, np.uint8)
            img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
        else:
            return OCRResponse(
                success=False,
                error="No image provided"
            )
        
        # 保存原始尺寸用于位置计算
        original_h, original_w = img.shape[:2]
        
        # 调整图像大小
        img, ratio = resize_image(img, max_size=1000)
        resized_h, resized_w = img.shape[:2]
        
        # 计算缩放比例
        scale_x = original_w / resized_w
        scale_y = original_h / resized_h
        
        # 执行OCR
        result = ocr.predict(img, use_textline_orientation=False)
        
        # 解析结果
        if isinstance(result, list) and len(result) > 0:
            ocr_result = result[0]
            
            if 'rec_texts' in ocr_result and 'rec_scores' in ocr_result and 'det_boxes' in ocr_result:
                texts = ocr_result['rec_texts']
                scores = ocr_result['rec_scores']
                boxes = ocr_result['det_boxes']
                
                # 构建响应
                ocr_results = []
                for text, score, box in zip(texts, scores, boxes):
                    # 计算文本位置 (使用边界框的左上角坐标)
                    x = int(min(box[:, 0]) * scale_x)
                    y = int(min(box[:, 1]) * scale_y)
                    
                    ocr_results.append({
                        'text': text,
                        'confidence': float(score),
                        'position': [x, y]
                    })
                
                return OCRResponse(
                    success=True,
                    results=ocr_results,
                    count=len(ocr_results)
                )
        
        return OCRResponse(
            success=True,
            results=[],
            count=0
        )
        
    except Exception as e:
        return OCRResponse(
            success=False,
            error=str(e)
        )


@app.post("/ocr/json", response_model=OCRResponse)
async def ocr_api_json(request: OCRRequest):
    """OCR API端点 (JSON请求体)"""
    try:
        # 处理Base64编码的图像
        image_data = base64.b64decode(request.image_base64)
        npimg = np.frombuffer(image_data, np.uint8)
        img = cv2.imdecode(npimg, cv2.IMREAD_COLOR)
        
        # 保存原始尺寸用于位置计算
        original_h, original_w = img.shape[:2]
        
        # 调整图像大小
        img, ratio = resize_image(img, max_size=1000)
        resized_h, resized_w = img.shape[:2]
        
        # 计算缩放比例
        scale_x = original_w / resized_w
        scale_y = original_h / resized_h
        
        # 执行OCR
        result = ocr.predict(img, use_textline_orientation=False)
        
        # 解析结果
        if isinstance(result, list) and len(result) > 0:
            ocr_result = result[0]
            
            if 'rec_texts' in ocr_result and 'rec_scores' in ocr_result and 'det_boxes' in ocr_result:
                texts = ocr_result['rec_texts']
                scores = ocr_result['rec_scores']
                boxes = ocr_result['det_boxes']
                
                # 构建响应
                ocr_results = []
                for text, score, box in zip(texts, scores, boxes):
                    # 计算文本位置 (使用边界框的左上角坐标)
                    x = int(min(box[:, 0]) * scale_x)
                    y = int(min(box[:, 1]) * scale_y)
                    
                    ocr_results.append({
                        'text': text,
                        'confidence': float(score),
                        'position': [x, y]
                    })
                
                return OCRResponse(
                    success=True,
                    results=ocr_results,
                    count=len(ocr_results)
                )
        
        return OCRResponse(
            success=True,
            results=[],
            count=0
        )
        
    except Exception as e:
        return OCRResponse(
            success=False,
            error=str(e)
        )


@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {
        'status': 'healthy',
        'service': 'PaddleOCR Service'
    }


@app.get("/")
async def root():
    """根路径，返回API信息"""
    return {
        "message": "PaddleOCR Service is running",
        "docs": "/docs",
        "health": "/health",
        "ocr_endpoint": "/ocr (POST)"
    }


if __name__ == "__main__":
    print("启动PaddleOCR服务...")
    print("服务地址: http://localhost:8000")
    print("API文档: http://localhost:8000/docs")
    print("健康检查: http://localhost:8000/health")
    print("OCR接口: http://localhost:8000/ocr (POST)")
    uvicorn.run(app, host="0.0.0.0", port=8000)
