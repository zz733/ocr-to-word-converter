#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
详细检查生成的Word文档内容
"""

from docx import Document


def detailed_word_content_check(docx_path):
    """详细检查Word文档内容"""
    try:
        # 打开Word文档
        doc = Document(docx_path)
        
        print(f"详细检查文档: {docx_path}")
        print("=" * 60)
        
        # 读取所有段落
        paragraphs = doc.paragraphs
        print(f"总段落数: {len(paragraphs)}")
        
        # 显示所有段落的内容
        print("\n完整文档内容:")
        print("-" * 40)
        for i, paragraph in enumerate(paragraphs):
            text = paragraph.text.strip()
            if text:  # 只显示非空段落
                # 检查段落样式
                style = paragraph.style.name if paragraph.style else "无样式"
                print(f"{i+1:2d}. [{style}] {text}")
            else:
                print(f"{i+1:2d}. [空段落]")
        
        # 读取所有表格
        tables = doc.tables
        print(f"\n表格数量: {len(tables)}")
        
        for i, table in enumerate(tables):
            print(f"\n表格 {i+1}:")
            for j, row in enumerate(table.rows):
                row_data = [cell.text.strip() for cell in row.cells]
                print(f"  行{j+1}: | " + " | ".join(row_data) + " |")
        
        # 检查文档属性
        print(f"\n文档属性:")
        print(f"- 页面宽度: {doc.sections[0].page_width if doc.sections else 'N/A'}")
        print(f"- 页面高度: {doc.sections[0].page_height if doc.sections else 'N/A'}")
        print(f"- 上边距: {doc.sections[0].top_margin if doc.sections else 'N/A'}")
        print(f"- 下边距: {doc.sections[0].bottom_margin if doc.sections else 'N/A'}")
        print(f"- 左边距: {doc.sections[0].left_margin if doc.sections else 'N/A'}")
        print(f"- 右边距: {doc.sections[0].right_margin if doc.sections else 'N/A'}")
        
        return True
        
    except Exception as e:
        print(f"检查Word文档时出错: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """主函数"""
    docx_path = 'final_precise_layout_result.docx'
    
    print('详细检查生成的Word文档内容...')
    detailed_word_content_check(docx_path)


if __name__ == '__main__':
    main()
