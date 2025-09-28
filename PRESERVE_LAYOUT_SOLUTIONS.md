# 保持原始排版的OCR结果到Word文档解决方案

本文档介绍了如何将OCR识别结果保存为保持原始排版的Word文档。

## 方案概览

1. **Python方案** - 使用python-docx库直接生成保持原始排版的Word文档
2. **Java方案** - 使用Apache POI库生成保持原始排版的Word文档
3. **混合方案** - Java调用Python服务并生成保持原始排版的Word文档

## 方案1: Python方案 (推荐)

### 文件
- `simple_preserve_layout.py` - 简单版本的保持原始排版OCR结果处理
- `advanced_ocr_to_word.py` - 高级版本的保持原始排版OCR结果处理

### 特点
- 直接在Python中处理位置信息
- 根据文本在图像中的位置保持原始排版
- 按行分组并按X坐标排序
- 生成的Word文档尽可能接近原始图像的布局

### 使用方法

```bash
# 安装依赖
pip install python-docx opencv-python numpy

# 运行
python3 simple_preserve_layout.py
```

### 生成的文档特点
1. 标题和基本信息
2. 按原始位置排列的文本内容
3. 保持行间距和文本顺序
4. 根据置信度设置字体样式

## 方案2: Java方案

### 文件
- `PreserveLayoutOCRToWord.java` - Java版本的保持原始排版OCR结果处理
- `pom.xml` - Maven依赖管理文件

### 特点
- 使用Apache POI库生成Word文档
- 通过HTTP调用FastAPI服务获取OCR结果
- 根据位置信息保持原始排版
- 按行分组并按X坐标排序

### 使用方法

```bash
# 使用Maven编译和运行
mvn compile
mvn exec:java -Dexec.mainClass="PreserveLayoutOCRToWord"

# 或者打包后运行
mvn package
java -jar target/paddleocr-word-1.0-SNAPSHOT.jar
```

## 方案3: 混合方案

### 文件
- `ocr_service.py` - FastAPI OCR服务 (已更新以返回位置信息)
- `test_preserve_layout.py` - 测试保持原始排版的OCR服务

### 特点
- FastAPI服务返回文本位置信息
- Java客户端处理位置信息并生成Word文档
- 真正基于OCR识别的位置信息保持排版

### 使用方法

```bash
# 启动OCR服务
source ocr_env/bin/activate
python3 ocr_service.py

# 在另一个终端中运行Java客户端
mvn exec:java -Dexec.mainClass="PreserveLayoutOCRToWord"
```

## 位置信息处理

### 位置信息格式
```json
{
  "text": "示例文本",
  "confidence": 0.999,
  "position": [x, y]  // 左上角坐标
}
```

### 排版保持算法
1. **按Y坐标排序** - 保持垂直顺序
2. **按行分组** - 将相近Y坐标的文本分为一行
3. **按X坐标排序** - 保持水平顺序
4. **生成段落** - 每行生成一个Word段落

## 生成的Word文档特点

1. **标题和信息**
   - 文档标题
   - 图像路径和尺寸
   - 识别时间

2. **保持原始排版**
   - 文本按原始位置排列
   - 行间距保持一致
   - 文本顺序正确

3. **样式设置**
   - 根据置信度设置字体样式
   - 低置信度文本加粗显示
   - 保持清晰的文档结构

## 注意事项

1. **位置信息** - 确保OCR服务返回文本位置信息
2. **图像尺寸** - 需要原始图像尺寸用于位置计算
3. **行高阈值** - 合理设置行高阈值以正确分组
4. **字体样式** - 可根据需要自定义字体样式
5. **依赖管理** - 确保所有依赖正确安装

## 故障排除

1. **位置信息缺失** - 检查OCR服务是否返回位置信息
2. **排版错乱** - 调整行高阈值参数
3. **依赖缺失** - 确保安装所有必需的Python和Java依赖
4. **编码问题** - 确保正确处理中文字符
5. **内存不足** - 大图像建议先压缩处理

## 示例输出

生成的Word文档将包含以下内容：

```
OCR识别结果 (保持原始排版)
图像路径: /Users/liuguanghua/Pictures/1.png
图像尺寸: 1170x2532
识别时间: 2025-09-28 10:30:15
=========================================
识别结果 (保持原始排版):
07:34 ×                    全部账单
     友阿奥特莱斯         -469.00
当前状态 支付成功
支付时间 2023年9月9日17:20:18
商品 友阿奥特莱斯
商户全称 湖南友谊阿波罗商业股份有限公司友 阿奥特莱斯分公司
收单机构 银联商务股份有限公司
由中国银联股份有限公司提供收款清 算服务
支付方式 平安银行信用卡(9407)
交易单号 4200057851202309096793690688
商户单号 可在支持的商户扫码退款
20230909183216109661372723
账单服务
```

## 完整文件列表

1. `simple_preserve_layout.py` - Python简单版本
2. `advanced_ocr_to_word.py` - Python高级版本
3. `PreserveLayoutOCRToWord.java` - Java版本
4. `ocr_service.py` - FastAPI OCR服务
5. `test_preserve_layout.py` - 测试脚本
6. `pom.xml` - Maven配置文件
7. `preserve_layout_result.docx` - 生成的Word文档示例

您可以根据项目需求选择最适合的方案。对于简单应用，推荐使用Python方案；对于Java项目，推荐使用Java方案。
