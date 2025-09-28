# Java集成PaddleOCR指南 (FastAPI版本)

本文档介绍了如何在Java项目中集成和使用PaddleOCR，使用FastAPI作为HTTP服务。

## 方法概览

2. **HTTP服务调用 (FastAPI)** - 适合Web应用和微服务架构
3. **直接Python调用** - 需要额外依赖，复杂但功能强大

## 方法1: 命令行调用 (推荐)

### 环境准备

首先需要创建虚拟环境并安装依赖：

```bash
# 创建虚拟环境
python3 -m venv ocr_env

# 激活虚拟环境
source ocr_env/bin/activate

# 安装依赖
pip install fastapi uvicorn python-multipart opencv-python paddleocr paddlepaddle

# 启动服务
python3 ocr_service.py
```

服务启动后会监听 `http://localhost:8000`

### 使用方式

```bash
# 编译Java文件
javac JavaOCRCaller.java
{{ ... }}
# 编译和运行结果解析示例
javac OCRExample.java
java OCRExample
```

## 保存为Word文档

我们提供了两种将OCR结果保存为Word文档的方案：

### 方案1: Java Apache POI

使用Apache POI库在Java中直接生成Word文档：

```bash
# 编译 (需要Maven管理依赖)
mvn compile

# 运行
mvn exec:java -Dexec.mainClass="OCRToWord"
```

### 方案2: Python python-docx

在Python中使用python-docx库生成Word文档：

```bash
# 安装依赖
pip install python-docx

# 运行
python3 ocr_to_word.py
```

### 方案3: 混合方案

Java调用Python服务获取OCR结果，再生成Word文档：

```bash
# 编译Java文件
javac OCRToWord.java

# 运行 (需要在classpath中包含Apache POI库)
java -cp ".:lib/*" OCRToWord
```

## 推荐方案

对于大多数应用场景，推荐使用**命令行调用**或**HTTP服务调用**：

1. **简单应用** - 使用命令行调用
2. **Web应用** - 使用HTTP服务调用 (FastAPI版本)
3. **高性能需求** - 考虑直接Python调用
4. **文档生成** - 使用Python方案或Java Apache POI方案

## 注意事项

1. 确保Python环境已安装PaddleOCR
2. 确保图像文件路径正确
3. 大图像建议先压缩处理
4. 生产环境建议使用HTTP服务方式
5. FastAPI服务默认端口为8000 (不是Flask的5000)
6. 确保虚拟环境已激活
7. 使用Apache POI需要管理Maven依赖
8. 使用python-docx需要安装相应Python包

## 示例输出

成功运行后，您将看到类似以下的输出：

{{ ... }}
4. **中文乱码** - 确保系统编码设置正确
5. **端口冲突** - FastAPI默认使用8000端口
6. **依赖缺失** - 确保安装了所有必需的依赖
7. **连接被拒绝** - 确保OCR服务正在运行
8. **模块未找到** - 确保在虚拟环境中安装了所有依赖
9. **Maven依赖问题** - 确保pom.xml配置正确
10. **Apache POI类未找到** - 确保classpath包含所有必需的jar文件

## API文档

FastAPI版本提供了自动生成的交互式API文档：

{{ ... }}

1. `JavaOCRCaller.java` - 命令行调用方式
2. `JavaOCRHttpClient.java` - HTTP服务调用方式 (支持三种请求方法)
3. `JavaOCRDirect.java` - 直接Python调用方式 (示例)
4. `OCRExample.java` - OCR结果解析示例
5. `OCRToWord.java` - OCR结果保存为Word文档
6. `ocr_service.py` - FastAPI OCR服务
7. `ocr_to_word.py` - Python OCR结果保存为Word文档
8. `pom.xml` - Maven依赖管理文件

您可以根据需要选择合适的方式集成到您的项目中。
