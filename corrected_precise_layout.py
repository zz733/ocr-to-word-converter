#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修正版高精度保持原始排版的OCR结果处理
"""

import cv2
import numpy as np
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from paddleocr import PaddleOCR
from datetime import datetime


def resize_image(img, max_size=1000):
    """调整图像大小以减少内存使用，同时保持宽高比"""
    h, w = img.shape[:2]
    if max(h, w) > max_size:
        ratio = max_size / max(h, w)
        new_h, new_w = int(h * ratio), int(w * ratio)
        img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        return img, ratio
    return img, 1.0


def corrected_precise_ocr_and_save_to_word(image_path, output_path="corrected_precise_layout_result.docx"):
    """修正版高精度OCR并保存为保持原始排版的Word文档"""
    try:
        # 加载图像
        print(f"加载图像: {image_path}")
        img = cv2.imread(image_path)
        if img is None:
            print(f"无法加载图像: {image_path}")
            return None
        
        original_h, original_w = img.shape[:2]
        print(f"原始图像尺寸: {original_w}x{original_h}")
        
        # 调整图像大小以提高处理速度
        img, ratio = resize_image(img, max_size=1000)
        resized_h, resized_w = img.shape[:2]
        print(f"调整后图像尺寸: {resized_w}x{resized_h}")
        
        # 计算缩放比例
        scale_x = original_w / resized_w
        scale_y = original_h / resized_h
        
        # 初始化PaddleOCR
        print("初始化PaddleOCR...")
        ocr = PaddleOCR(use_textline_orientation=True, lang='ch')
        
        # 执行OCR
        print("执行OCR识别...")
        result = ocr.predict(img)
        
        # 创建Word文档
        doc = Document()
        
        # 设置页面尺寸和边距
        sections = doc.sections
        for section in sections:
            # 根据图像比例设置页面方向
            if original_w > original_h:
                section.page_width = Inches(11.69)  # A4横向
                section.page_height = Inches(8.27)
                section.orientation = 1  # 横向
            else:
                section.page_width = Inches(8.27)  # A4纵向
                section.page_height = Inches(11.69)
                section.orientation = 0  # 纵向
            
            # 设置边距
            section.top_margin = Cm(0.5)
            section.bottom_margin = Cm(0.5)
            section.left_margin = Cm(0.5)
            section.right_margin = Cm(0.5)
        
        # 添加标题
        title = doc.add_heading('OCR识别结果 (修正版高精度保持原始排版)', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # 添加基本信息
        doc.add_paragraph(f'图像路径: {image_path}')
        doc.add_paragraph(f'原始尺寸: {original_w}x{original_h}')
        doc.add_paragraph(f'处理时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        
        # 添加分隔线
        doc.add_paragraph('=' * 60)
        
        # 处理OCR结果
        if isinstance(result, dict) and 'rec_texts' in result and 'rec_scores' in result and 'rec_polys' in result:
            texts = result['rec_texts']
            scores = result['rec_scores']
            polys = result['rec_polys']
            
            print(f"检测到 {len(texts)} 个文本区域")
            
            # 提取文本和位置信息
            ocr_data = []
            for i in range(len(texts)):
                text = texts[i]
                confidence = scores[i]
                poly = polys[i]
                
                # 计算原始坐标
                original_poly = [[int(point[0] * scale_x), int(point[1] * scale_y)] for point in poly]
                
                # 计算边界框的左上角和右下角坐标
                x_coords = [point[0] for point in original_poly]
                y_coords = [point[1] for point in original_poly]
                x_min, x_max = min(x_coords), max(x_coords)
                y_min, y_max = min(y_coords), max(y_coords)
                
                ocr_data.append({
                    'text': text,
                    'confidence': confidence,
                    'poly': original_poly,
                    'position': [x_min, y_min],
                    'width': x_max - x_min,
                    'height': y_max - y_min
                })
            
            # 按Y坐标排序
            ocr_data.sort(key=lambda x: x['position'][1])
            
            # 按行分组
            lines = group_text_by_lines(ocr_data, original_h)
            
            # 添加结果标题
            doc.add_heading('识别结果 (保持原始排版):', level=1)
            
            # 为每行创建段落并精确控制位置
            for line_idx, line in enumerate(lines):
                # 按X坐标排序
                line.sort(key=lambda x: x['position'][0])
                
                # 创建段落
                paragraph = doc.add_paragraph()
                paragraph_format = paragraph.paragraph_format
                paragraph_format.space_before = Pt(0)
                paragraph_format.space_after = Pt(2)  # 小间距
                
                # 添加文本
                for item_idx, item in enumerate(line):
                    text = item['text']
                    confidence = item['confidence']
                    
                    # 添加文本到段落
                    run = paragraph.add_run(text)
                    
                    # 根据置信度设置字体样式
                    if confidence < 0.8:
                        run.bold = True
                    
                    # 添加空格分隔符
                    if item_idx < len(line) - 1:
                        paragraph.add_run(' ')
            
            # 添加统计信息
            doc.add_paragraph('')
            doc.add_paragraph(f'总计识别文本: {len(ocr_data)} 个')
            if ocr_data:
                avg_confidence = np.mean([item['confidence'] for item in ocr_data])
                doc.add_paragraph(f'平均置信度: {avg_confidence:.3f}')
        
        # 保存文档
        doc.save(output_path)
        print(f'修正版高精度保持原始排版的Word文档已保存到: {output_path}')
        return output_path
        
    except Exception as e:
        print(f'生成修正版高精度保持原始排版的Word文档时出错: {e}')
        import traceback
        traceback.print_exc()
        return None


def group_text_by_lines(ocr_data, image_height):
    """根据Y坐标将文本按行分组"""
    if not ocr_data:
        return []
    
    # 定义行高阈值 (图像高度的1.5%)
    line_threshold = image_height * 0.015
    
    lines = []
    current_line = [ocr_data[0]]
    last_y = ocr_data[0]['position'][1]
    
    for i in range(1, len(ocr_data)):
        current_y = ocr_data[i]['position'][1]
        
        # 如果Y坐标差异小于阈值，认为在同一行
        if abs(current_y - last_y) < line_threshold:
            current_line.append(ocr_data[i])
        else:
            # 开始新行
            lines.append(current_line)
            current_line = [ocr_data[i]]
        
        last_y = current_y
    
    # 添加最后一行
    if current_line:
        lines.append(current_line)
    
    return lines


def main():
    """主函数"""
    image_path = '/Users/liuguanghua/Pictures/1.png'
    output_path = 'corrected_precise_layout_result.docx'
    
    print('修正版高精度保持原始排版的OCR处理...')
    result = corrected_precise_ocr_and_save_to_word(image_path, output_path)
    
    if result:
        print(f'成功保存到: {result}')
    else:
        print('处理失败')


if __name__ == '__main__':
    main()
