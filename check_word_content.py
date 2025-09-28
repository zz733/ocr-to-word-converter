#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
检查生成的Word文档内容
"""

from docx import Document


def check_word_content(docx_path):
    """检查Word文档内容"""
    try:
        # 打开Word文档
        doc = Document(docx_path)
        
        print(f"检查文档: {docx_path}")
        print("=" * 50)
        
        # 读取所有段落
        paragraphs = doc.paragraphs
        print(f"总段落数: {len(paragraphs)}")
        
        # 显示前20个段落的内容
        print("\n文档内容预览:")
        print("-" * 30)
        for i, paragraph in enumerate(paragraphs[:20]):
            text = paragraph.text.strip()
            if text:  # 只显示非空段落
                print(f"{i+1:2d}. {text}")
        
        # 如果还有更多段落
        if len(paragraphs) > 20:
            print(f"... 还有 {len(paragraphs) - 20} 个段落")
        
        # 读取所有表格
        tables = doc.tables
        print(f"\n表格数量: {len(tables)}")
        
        for i, table in enumerate(tables):
            print(f"\n表格 {i+1}:")
            for row in table.rows[:5]:  # 只显示前5行
                row_data = [cell.text.strip() for cell in row.cells]
                print("  | " + " | ".join(row_data) + " |")
            if len(table.rows) > 5:
                print(f"  ... 还有 {len(table.rows) - 5} 行")
        
        return True
        
    except Exception as e:
        print(f"检查Word文档时出错: {e}")
        return False


def main():
    """主函数"""
    docx_path = 'final_precise_layout_result.docx'
    
    print('检查生成的Word文档内容...')
    check_word_content(docx_path)


if __name__ == '__main__':
    main()
