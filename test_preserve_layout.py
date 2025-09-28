#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试保持原始排版的OCR服务
"""

import requests
import base64
import json


def test_preserve_layout_ocr():
    """测试保持原始排版的OCR"""
    # 图像路径
    image_path = '/Users/liuguanghua/Pictures/1.png'
    
    # 读取图像文件
    with open(image_path, 'rb') as f:
        files = {'image': (image_path, f, 'image/png')}
        
        # 发送POST请求
        response = requests.post('http://localhost:8000/ocr', files=files)
        
        # 解析响应
        if response.status_code == 200:
            result = response.json()
            print("OCR结果:")
            print(json.dumps(result, ensure_ascii=False, indent=2))
            
            if result.get('success'):
                print(f"\n检测到 {result.get('count', 0)} 个文本区域:")
                for i, item in enumerate(result.get('results', []), 1):
                    text = item.get('text', '')
                    confidence = item.get('confidence', 0)
                    position = item.get('position', [0, 0])
                    print(f"  {i:2d}. {text} (置信度: {confidence:.3f}, 位置: [{position[0]}, {position[1]}])")
            else:
                print(f"OCR失败: {result.get('error', '未知错误')}")
        else:
            print(f"请求失败，状态码: {response.status_code}")
            print(response.text)


def main():
    """主函数"""
    print("测试保持原始排版的OCR服务...")
    test_preserve_layout_ocr()


if __name__ == '__main__':
    main()
