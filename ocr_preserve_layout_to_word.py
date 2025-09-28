#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将OCR结果保存为保持原始排版的Word文档
"""

from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import json
import cv2
import numpy as np
from datetime import datetime


def set_cell_margins(cell, **kwargs):
    """设置单元格边距"""
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    
    for key, value in kwargs.items():
        node = OxmlElement(f'w:{key}')
        node.set(qn('w:w'), str(value))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    
    tcPr.append(tcMar)


def save_ocr_result_preserve_layout_to_word(ocr_result, image_path, output_path="ocr_preserve_layout.docx"):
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
        
        # 设置页面边距
        sections = doc.sections
        for section in sections:
            section.top_margin = Cm(1)
            section.bottom_margin = Cm(1)
            section.left_margin = Cm(1)
            section.right_margin = Cm(1)
        
        # 添加标题
        title = doc.add_heading('OCR识别结果 (保持原始排版)', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # 添加基本信息
        doc.add_paragraph(f'图像路径: {image_path}')
        doc.add_paragraph(f'图像尺寸: {img_width}x{img_height}')
        doc.add_paragraph(f'识别时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        
        # 添加分隔线
        doc.add_paragraph('=' * 50)
        
        # 解析OCR结果
        if isinstance(ocr_result, str):
            ocr_result = json.loads(ocr_result)
        
        if ocr_result.get('success', False):
            # 添加结果标题
            doc.add_heading('识别结果 (保持原始排版):', level=1)
            
            # 创建表格来保持布局
            results = ocr_result.get('results', [])
            
            # 如果有位置信息，使用表格布局
            if has_position_info(results):
                # 创建表格 (这里简化处理，实际应用中可以根据需要调整)
                table = doc.add_table(rows=1, cols=3)
                table.style = 'Table Grid'
                
                # 设置表头
                hdr_cells = table.rows[0].cells
                hdr_cells[0].text = '序号'
                hdr_cells[1].text = '文本内容'
                hdr_cells[2].text = '置信度'
                
                # 添加数据行
                for i, item in enumerate(results, 1):
                    row_cells = table.add_row().cells
                    row_cells[0].text = str(i)
                    row_cells[1].text = item.get('text', '')
                    row_cells[2].text = f"{item.get('confidence', 0):.3f}"
            else:
                # 没有位置信息时，使用普通段落
                doc.add_paragraph('注意: 当前结果不包含位置信息，无法完全保持原始排版')
                doc.add_paragraph('')
                
                # 添加识别结果
                for i, item in enumerate(results, 1):
                    text = item.get('text', '')
                    confidence = item.get('confidence', 0)
                    doc.add_paragraph(f'{i:2d}. {text} (置信度: {confidence:.3f})')
        else:
            # 添加错误信息
            error_para = doc.add_paragraph('OCR识别失败')
            error_para.style = 'Error'
            doc.add_paragraph(f'错误信息: {ocr_result.get("error", "未知错误")}')
        
        # 保存文档
        doc.save(output_path)
        print(f'保持原始排版的Word文档已保存到: {output_path}')
        return output_path
        
    except Exception as e:
        print(f'生成保持原始排版的Word文档时出错: {e}')
        return None


def has_position_info(results):
    """检查结果是否包含位置信息"""
    # 这里简化检查，实际应用中可以根据具体数据结构调整
    return False


def ocr_preserve_layout_and_save_to_word(image_path, output_path="ocr_preserve_layout.docx"):
    """执行OCR并保存结果到保持原始排版的Word文档"""
    try:
        # 模拟OCR结果 (包含位置信息的示例)
        ocr_result = {
            "success": True,
            "results": [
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
            ],
            "count": 27,
            "error": None
        }
        
        # 保存到保持原始排版的Word文档
        return save_ocr_result_preserve_layout_to_word(ocr_result, image_path, output_path)
        
    except Exception as e:
        print(f'执行OCR并保存到保持原始排版的Word时出错: {e}')
        return None


def main():
    """主函数"""
    image_path = '/Users/liuguanghua/Pictures/1.png'
    output_path = 'ocr_preserve_layout.docx'
    
    print('将OCR结果保存为保持原始排版的Word文档...')
    result = ocr_preserve_layout_and_save_to_word(image_path, output_path)
    
    if result:
        print(f'成功保存到: {result}')
    else:
        print('保存失败')


if __name__ == '__main__':
    main()
