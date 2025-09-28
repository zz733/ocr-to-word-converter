#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
OCR到Word文档转换工具启动脚本
"""

import os
import sys
import argparse
from final_precise_layout import final_precise_ocr_and_save_to_word


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='OCR到Word文档转换工具')
    parser.add_argument('-i', '--input', required=True, help='输入图像路径')
    parser.add_argument('-o', '--output', default='ocr_result.docx', help='输出Word文档路径')
    
    args = parser.parse_args()
    
    # 检查输入文件是否存在
    if not os.path.exists(args.input):
        print(f"错误: 输入文件不存在: {args.input}")
        sys.exit(1)
    
    # 执行OCR到Word转换
    print(f"开始处理: {args.input}")
    result = final_precise_ocr_and_save_to_word(args.input, args.output)
    
    if result:
        print(f"处理完成，结果已保存到: {result}")
    else:
        print("处理失败")
        sys.exit(1)


if __name__ == '__main__':
    main()
