#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
将OCR结果保存为Word文档
"""

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import json
import os
from datetime import datetime


def save_ocr_result_to_word(ocr_result, image_path, output_path="ocr_result.docx"):
    """将OCR结果保存为Word文档"""
    try:
        # 创建Word文档
        doc = Document()
        
        # 添加标题
        title = doc.add_heading('OCR识别结果', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # 添加基本信息
        doc.add_paragraph(f'图像路径: {image_path}')
        doc.add_paragraph(f'识别时间: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}')
        
        # 添加分隔线
        doc.add_paragraph('=' * 50)
        
        # 解析OCR结果
        if isinstance(ocr_result, str):
            ocr_result = json.loads(ocr_result)
        
        if ocr_result.get('success', False):
            # 添加结果标题
            doc.add_heading('识别结果:', level=1)
            
            # 添加识别结果
            results = ocr_result.get('results', [])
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
        print(f'Word文档已保存到: {output_path}')
        return output_path
        
    except Exception as e:
        print(f'生成Word文档时出错: {e}')
        return None


def ocr_and_save_to_word(image_path, output_path="ocr_result.docx"):
    """执行OCR并保存结果到Word文档"""
    try:
        # 这里应该调用实际的OCR服务
        # 为了演示，我们使用模拟数据
        
        # 模拟OCR结果
        ocr_result = {
            "success": True,
            "results": [
                {"text": "全部账单", "confidence": 0.9994292259216309},
                {"text": "友阿奥特莱斯", "confidence": 0.9980564713478088},
                {"text": "-469.00", "confidence": 0.9997771382331848},
                {"text": "当前状态", "confidence": 0.9996343851089478},
                {"text": "支付成功", "confidence": 0.999443531036377},
                {"text": "支付时间", "confidence": 0.9998679757118225},
                {"text": "2023年9月9日17:20:18", "confidence": 0.9636075496673584},
                {"text": "商品", "confidence": 0.9999316334724426},
                {"text": "友阿奥特莱斯", "confidence": 0.9988760948181152},
                {"text": "商户全称", "confidence": 0.9997984170913696},
                {"text": "湖南友谊阿波罗商业股份有限公司友", "confidence": 0.9980981349945068},
                {"text": "阿奥特莱斯分公司", "confidence": 0.9987870454788208},
                {"text": "收单机构", "confidence": 0.9997724294662476},
                {"text": "银联商务股份有限公司", "confidence": 0.9998182058334351},
                {"text": "由中国银联股份有限公司提供收款清", "confidence": 0.999183177947998},
                {"text": "算服务", "confidence": 0.9997860789299011},
                {"text": "支付方式", "confidence": 0.9999340772628784},
                {"text": "平安银行信用卡(9407)", "confidence": 0.9897300004959106},
                {"text": "交易单号", "confidence": 0.9998446702957153},
                {"text": "4200057851202309096793690688", "confidence": 0.9997906684875488},
                {"text": "商户单号", "confidence": 0.9999063014984131},
                {"text": "可在支持的商户扫码退款", "confidence": 0.9995130896568298},
                {"text": "20230909183216109661372723", "confidence": 0.9999151825904846},
                {"text": "账单服务", "confidence": 0.9994788765907288}
            ],
            "count": 24,
            "error": None
        }
        
        # 保存到Word文档
        return save_ocr_result_to_word(ocr_result, image_path, output_path)
        
    except Exception as e:
        print(f'执行OCR并保存到Word时出错: {e}')
        return None


def main():
    """主函数"""
    image_path = '/Users/liuguanghua/Pictures/1.png'
    output_path = 'ocr_result.docx'
    
    print('将OCR结果保存为Word文档...')
    result = ocr_and_save_to_word(image_path, output_path)
    
    if result:
        print(f'成功保存到: {result}')
    else:
        print('保存失败')


if __name__ == '__main__':
    main()
