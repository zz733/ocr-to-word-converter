#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简单版本的保持原始排版OCR结果处理
"""

import requests
import base64
import json
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import cv2
import numpy as np


def save_ocr_result_preserve_layout_to_word(image_path, output_path="preserve_layout_result.docx"):
    """将OCR结果保存为保持原始排版的Word文档"""
    try:
        # 加载图像以获取尺寸
        img = cv2.imread(image_path)
        if img is None:
            print(f"无法加载图像: {image_path}")
            return None
        
        img_height, img_width = img.shape[:2]
        print(f"图像尺寸: {img_width}x{img_height}")
        
        # 创建Word文档
        doc = Document()
        
        # 添加标题
        title = doc.add_heading('OCR识别结果 (保持原始排版)', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # 添加基本信息
        doc.add_paragraph(f'图像路径: {image_path}')
        doc.add_paragraph(f'图像尺寸: {img_width}x{img_height}')
        doc.add_paragraph(f'识别时间: {__import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        
        # 添加分隔线
        doc.add_paragraph('=' * 50)
        
        # 添加说明
        doc.add_paragraph('注意: 当前版本使用模拟位置信息来演示保持原始排版的效果')
        doc.add_paragraph('')
        
        # 模拟OCR结果 (基于您之前的结果，包含位置信息)
        ocr_results = [
            {"text": "07:34", "confidence": 0.986, "position": [32, 17]},
            {"text": "×", "confidence": 0.942, "position": [19, 67]},
            {"text": "全部账单", "confidence": 1.000, "position": [356, 67]},
            {"text": "友阿奥特莱斯", "confidence": 0.997, "position": [168, 209]},
            {"text": "-469.00", "confidence": 1.000, "position": [165, 261]},
            {"text": "当前状态", "confidence": 1.000, "position": [36, 391]},
            {"text": "支付成功", "confidence": 0.999, "position": [138, 390]},
            {"text": "支付时间", "confidence": 1.000, "position": [35, 424]},
            {"text": "2023年9月9日17:20:18", "confidence": 0.969, "position": [139, 425]},
            {"text": "商品", "confidence": 1.000, "position": [33, 456]},
            {"text": "友阿奥特莱斯", "confidence": 0.998, "position": [139, 458]},
            {"text": "商户全称", "confidence": 1.000, "position": [35, 491]},
            {"text": "湖南友谊阿波罗商业股份有限公司友", "confidence": 0.998, "position": [139, 493]},
            {"text": "阿奥特莱斯分公司", "confidence": 0.997, "position": [139, 515]},
            {"text": "收单机构", "confidence": 1.000, "position": [35, 547]},
            {"text": "银联商务股份有限公司", "confidence": 1.000, "position": [139, 548]},
            {"text": "由中国银联股份有限公司提供收款清", "confidence": 0.999, "position": [140, 578]},
            {"text": "算服务", "confidence": 1.000, "position": [137, 599]},
            {"text": "支付方式", "confidence": 1.000, "position": [35, 633]},
            {"text": "平安银行信用卡(9407)", "confidence": 0.977, "position": [139, 634]},
            {"text": "交易单号", "confidence": 1.000, "position": [35, 666]},
            {"text": "4200057851202309096793690688", "confidence": 0.999, "position": [139, 668]},
            {"text": "商户单号", "confidence": 1.000, "position": [35, 699]},
            {"text": "可在支持的商户扫码退款", "confidence": 0.999, "position": [140, 701]},
            {"text": "20230909183216109661372723", "confidence": 1.000, "position": [92, 819]},
            {"text": "账单服务", "confidence": 0.999, "position": [35, 926]}
        ]
        
        # 按Y坐标排序
        sorted_results = sorted(ocr_results, key=lambda x: x['position'][1])
        
        # 按行分组
        lines = group_by_lines(sorted_results, img_height)
        
        # 添加结果标题
        doc.add_heading('识别结果 (保持原始排版):', level=1)
        
        # 为每行创建段落
        for line in lines:
            # 按X坐标排序
            line_sorted = sorted(line, key=lambda x: x['position'][0])
            
            # 创建段落
            paragraph = doc.add_paragraph()
            
            # 添加文本
            for item in line_sorted:
                text = item['text']
                confidence = item['confidence']
                x, y = item['position']
                
                # 添加文本到段落
                run = paragraph.add_run(text + ' ')
                
                # 可以根据置信度设置字体样式
                if confidence < 0.8:
                    run.bold = True
            
            # 设置段落格式
            paragraph_format = paragraph.paragraph_format
            paragraph_format.space_before = Pt(0)
            paragraph_format.space_after = Pt(0)
        
        # 保存文档
        doc.save(output_path)
        print(f'保持原始排版的Word文档已保存到: {output_path}')
        return output_path
        
    except Exception as e:
        print(f'生成保持原始排版的Word文档时出错: {e}')
        import traceback
        traceback.print_exc()
        return None


def group_by_lines(results, img_height):
    """按行分组结果"""
    if not results:
        return []
    
    lines = []
    current_line = [results[0]]
    last_y = results[0]['position'][1]
    
    # 定义行高阈值 (图像高度的2%)
    line_threshold = img_height * 0.02
    
    for i in range(1, len(results)):
        current_y = results[i]['position'][1]
        
        # 如果Y坐标差异小于阈值，认为在同一行
        if abs(current_y - last_y) < line_threshold:
            current_line.append(results[i])
        else:
            # 开始新行
            lines.append(current_line)
            current_line = [results[i]]
        
        last_y = current_y
    
    # 添加最后一行
    if current_line:
        lines.append(current_line)
    
    return lines


def main():
    """主函数"""
    image_path = '/Users/liuguanghua/Pictures/1.png'
    output_path = 'preserve_layout_result.docx'
    
    print('将OCR结果保存为保持原始排版的Word文档...')
    result = save_ocr_result_preserve_layout_to_word(image_path, output_path)
    
    if result:
        print(f'成功保存到: {result}')
    else:
        print('保存失败')


if __name__ == '__main__':
    main()
