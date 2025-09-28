#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
排版对比工具 - 可视化OCR结果与原始图像的对比
"""

import cv2
import numpy as np
from paddleocr import PaddleOCR
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.font_manager import FontProperties
import json
from datetime import datetime


def resize_image(img, max_size=800):
    """调整图像大小以适合显示"""
    h, w = img.shape[:2]
    if max(h, w) > max_size:
        ratio = max_size / max(h, w)
        new_h, new_w = int(h * ratio), int(w * ratio)
        img = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
        return img, ratio
    return img, 1.0


def visualize_ocr_layout(image_path, output_path="layout_comparison.png"):
    """可视化OCR结果布局"""
    try:
        # 加载图像
        print(f"加载图像: {image_path}")
        img = cv2.imread(image_path)
        if img is None:
            print(f"无法加载图像: {image_path}")
            return None
        
        # 转换BGR到RGB
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        original_h, original_w = img_rgb.shape[:2]
        print(f"原始图像尺寸: {original_w}x{original_h}")
        
        # 调整图像大小以适合显示
        img_display, ratio = resize_image(img_rgb, max_size=800)
        display_h, display_w = img_display.shape[:2]
        print(f"显示图像尺寸: {display_w}x{display_h}")
        
        # 计算缩放比例
        scale_x = display_w / original_w
        scale_y = display_h / original_h
        
        # 初始化PaddleOCR
        print("初始化PaddleOCR...")
        ocr = PaddleOCR(use_angle_cls=True, lang='ch')
        
        # 执行OCR
        print("执行OCR识别...")
        result = ocr.ocr(img, cls=True)
        
        # 创建可视化图表
        fig, ax = plt.subplots(1, 1, figsize=(12, 12 * display_h / display_w))
        ax.imshow(img_display)
        ax.set_title('OCR识别结果布局可视化', fontsize=16, pad=20)
        
        # 处理OCR结果
        if result is not None and len(result) > 0 and result[0] is not None:
            print(f"检测到 {len(result[0])} 个文本区域")
            
            # 为每个文本区域绘制边界框
            for i, line in enumerate(result[0]):
                box = line[0]  # 边界框
                text = line[1][0]  # 文本
                confidence = line[1][1]  # 置信度
                
                # 计算显示坐标
                display_box = [[int(point[0] * scale_x), int(point[1] * scale_y)] for point in box]
                
                # 创建多边形
                polygon = patches.Polygon(display_box, linewidth=1, edgecolor='red', facecolor='none', alpha=0.7)
                ax.add_patch(polygon)
                
                # 添加文本标签
                x_coords = [point[0] for point in display_box]
                y_coords = [point[1] for point in display_box]
                text_x = min(x_coords)
                text_y = min(y_coords) - 5  # 在框上方显示文本
                
                # 根据置信度设置颜色
                if confidence >= 0.95:
                    color = 'green'
                elif confidence >= 0.8:
                    color = 'orange'
                else:
                    color = 'red'
                
                # 添加文本
                ax.text(text_x, text_y, f'{text} ({confidence:.2f})', 
                       fontsize=8, color=color, weight='bold',
                       bbox=dict(boxstyle="round,pad=0.3", facecolor="white", alpha=0.7))
        
        # 设置图表属性
        ax.axis('off')
        plt.tight_layout()
        
        # 保存图像
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()
        
        print(f'布局对比图像已保存到: {output_path}')
        
        # 生成报告
        report_path = output_path.replace('.png', '_report.txt')
        generate_layout_report(result, image_path, report_path)
        
        return output_path
        
    except Exception as e:
        print(f'生成布局对比图像时出错: {e}')
        import traceback
        traceback.print_exc()
        return None


def generate_layout_report(ocr_result, image_path, report_path):
    """生成布局分析报告"""
    try:
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write("OCR布局分析报告\n")
            f.write("=" * 50 + "\n")
            f.write(f"图像路径: {image_path}\n")
            f.write(f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            if ocr_result is not None and len(ocr_result) > 0 and ocr_result[0] is not None:
                f.write(f"检测到文本区域: {len(ocr_result[0])} 个\n\n")
                
                # 按置信度排序
                sorted_results = sorted(ocr_result[0], key=lambda x: x[1][1], reverse=True)
                
                f.write("文本区域详情:\n")
                f.write("-" * 30 + "\n")
                for i, line in enumerate(sorted_results, 1):
                    box = line[0]
                    text = line[1][0]
                    confidence = line[1][1]
                    
                    # 计算边界框坐标
                    x_coords = [point[0] for point in box]
                    y_coords = [point[1] for point in box]
                    x_min, x_max = min(x_coords), max(x_coords)
                    y_min, y_max = min(y_coords), max(y_coords)
                    
                    f.write(f"{i:2d}. 文本: {text}\n")
                    f.write(f"    置信度: {confidence:.3f}\n")
                    f.write(f"    位置: X[{x_min:.0f}-{x_max:.0f}], Y[{y_min:.0f}-{y_max:.0f}]\n")
                    f.write(f"    尺寸: {x_max-x_min:.0f}x{y_max-y_min:.0f}\n\n")
                
                # 统计信息
                confidences = [line[1][1] for line in ocr_result[0]]
                f.write("统计信息:\n")
                f.write("-" * 15 + "\n")
                f.write(f"平均置信度: {np.mean(confidences):.3f}\n")
                f.write(f"最高置信度: {np.max(confidences):.3f}\n")
                f.write(f"最低置信度: {np.min(confidences):.3f}\n")
                f.write(f"置信度标准差: {np.std(confidences):.3f}\n")
            else:
                f.write("未检测到文本区域\n")
        
        print(f'布局分析报告已保存到: {report_path}')
        
    except Exception as e:
        print(f'生成布局分析报告时出错: {e}')


def compare_layouts(original_image_path, word_document_path):
    """比较原始图像布局与Word文档布局"""
    print("布局比较功能说明:")
    print("1. 原始图像布局已通过 visualize_ocr_layout 函数可视化")
    print("2. Word文档布局已通过 precise_layout_ocr.py 生成")
    print("3. 可以通过以下方式比较布局:")
    print("   - 对比文本位置和顺序")
    print("   - 检查行间距和列对齐")
    print("   - 验证字体大小和样式")
    
    # 生成可视化对比
    visualize_ocr_layout(original_image_path, "layout_comparison.png")


def main():
    """主函数"""
    image_path = '/Users/liuguanghua/Pictures/1.png'
    word_path = 'precise_layout_result.docx'
    
    print('生成OCR布局可视化对比...')
    compare_layouts(image_path, word_path)


if __name__ == '__main__':
    main()
