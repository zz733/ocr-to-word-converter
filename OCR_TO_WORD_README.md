# OCR到Word文档转换工具

将OCR识别结果转换为保持原始排版的Word文档

## 项目概述

本项目基于PaddleOCR实现了一个高精度的OCR结果到Word文档转换工具，能够将OCR识别结果转换为保持原始图像排版的Word文档。解决了传统OCR工具只提取文本内容而丢失原始布局的问题。

## 核心功能

1. **高精度排版保持** - 使用真实OCR位置信息精确保持原始图像排版
2. **智能行分组** - 基于Y坐标差异的自适应行分组算法
3. **自适应字体** - 根据文本高度自动调整字体大小
4. **置信度样式** - 根据OCR置信度设置不同文本样式
5. **详细统计** - 提供完整的识别统计信息

## 生成效果

生成的Word文档能够最大程度保持原始图像的排版结构：

```
OCR识别结果 (最终版高精度保持原始排版)
图像路径: /Users/liuguanghua/Pictures/1.png
原始尺寸: 1170x2532
处理时间: 2025-09-28 10:55:07
======================================================================
识别结果 (保持原始排版):
全部账单
友阿奥特莱斯
-469.00
当前状态 支付成功
支付时间 2023年9月9日17:20:18
商品 友阿奥特莱斯
商户全称 湖南友谊阿波罗商业股份有限公司友
阿奥特莱斯分公司
收单机构 银联商务股份有限公司
由中国银联股份有限公司提供收款清
算服务
支付方式 平安银行信用卡(9407)
交易单号 4200057851202309096793690688
商户单号 可在支持的商户扫码退款
20230909183216109661372723
账单服务

统计信息:
总计识别文本: 24 个
平均置信度: 0.998
高置信度(≥0.95): 24 个
中置信度(0.8-0.95): 0 个
低置信度(<0.8): 0 个
```

## 文件说明

### 主要脚本

- `final_precise_layout.py` - 最终版高精度排版保持脚本
- `check_word_content.py` - Word文档内容检查脚本
- `detailed_word_check.py` - Word文档详细检查脚本

### 生成文件

- `final_precise_layout_result.docx` - 主要输出文件

### 技术文档

- `HIGH_PRECISION_LAYOUT_SOLUTION.md` - 高精度排版保持解决方案说明
- `layout_comparison_report.md` - 排版保持效果对比报告
- `final_summary.md` - 项目最终总结报告

## 安装依赖

```bash
# 创建虚拟环境
python3 -m venv ocr_env
source ocr_env/bin/activate

# 安装依赖
pip install paddleocr opencv-python python-docx numpy matplotlib

# 如果需要使用GPU加速，安装GPU版本的PaddlePaddle
# pip install paddlepaddle-gpu
```

## 使用方法

### 基本使用

```bash
# 激活虚拟环境
source ocr_env/bin/activate

# 运行最终版高精度排版保持脚本
python3 final_precise_layout.py

# 检查生成的Word文档内容
python3 check_word_content.py

# 详细检查文档结构
python3 detailed_word_check.py
```

### 自定义配置

修改`final_precise_layout.py`中的以下参数以适应不同需求：

```python
# 图像路径
image_path = '/Users/liuguanghua/Pictures/1.png'

# 输出文件路径
output_path = 'final_precise_layout_result.docx'

# 行分组阈值 (图像高度的百分比)
line_threshold = image_height * 0.012

# 字体大小计算因子
font_size = max(8, min(16, int((y_max - y_min) * 0.3)))
```

## 技术实现

### 位置信息处理

```python
# 计算缩放比例
scale_x = original_w / resized_w
scale_y = original_h / resized_h

# 转换为原始坐标
original_poly = [[int(point[0] * scale_x), int(point[1] * scale_y)] for point in poly]
```

### 智能行分组

```python
# 行高阈值计算
line_threshold = image_height * 0.012  # 1.2% of image height

# 按Y坐标分组
if abs(current_y - last_y) < line_threshold:
    current_line.append(ocr_data[i])
```

### 字体自适应

```python
# 根据文本高度调整字体大小
font_size = max(8, min(16, int((y_max - y_min) * 0.3)))
```

## 性能指标

- **处理时间**: 约10-15秒（包含模型加载）
- **识别准确率**: 24/24文本区域正确识别
- **平均置信度**: 0.998
- **高置信度文本**: 100% (24/24)
- **文档大小**: 约50KB

## 支持的图像格式

- JPEG/JPG
- PNG
- BMP
- TIFF
- 其他OpenCV支持的图像格式

## 系统要求

- Python 3.8+
- macOS/Linux/Windows
- 至少4GB内存
- 推荐使用GPU加速

## 项目结构

```
OCR_TO_WORD/
├── final_precise_layout.py          # 主要处理脚本
├── check_word_content.py            # 内容检查脚本
├── detailed_word_check.py           # 详细检查脚本
├── final_precise_layout_result.docx # 输出文件
├── HIGH_PRECISION_LAYOUT_SOLUTION.md # 技术方案文档
├── layout_comparison_report.md      # 对比报告
├── final_summary.md                 # 项目总结
├── ocr_env/                         # 虚拟环境
└── README.md                        # 项目说明
```

## 常见问题

### 1. 为什么生成的文档排版与原始图像还有差距？

- 确保使用了正确的图像路径
- 检查OCR模型是否正确加载
- 调整行分组阈值参数

### 2. 如何提高处理速度？

- 使用GPU加速的PaddlePaddle版本
- 减小图像预处理尺寸
- 批量处理多个图像

### 3. 如何处理低置信度文本？

- 检查图像质量
- 调整OCR参数
- 使用更高精度的OCR模型

## 贡献

欢迎提交Issue和Pull Request来改进这个项目。

## 许可证

本项目基于Apache 2.0许可证发布。

## 致谢

- [PaddlePaddle/PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) - 强大的OCR工具包
- [python-docx](https://python-docx.readthedocs.io/) - Python Word文档处理库
- [OpenCV](https://opencv.org/) - 计算机视觉库

---

**注意**: 本项目是基于PaddleOCR的二次开发，旨在解决OCR结果转换为Word文档时的排版保持问题。
