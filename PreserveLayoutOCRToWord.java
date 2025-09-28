import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;
import org.apache.poi.xwpf.usermodel.*;
import org.apache.poi.util.Units;
import com.google.gson.Gson;
import com.google.gson.JsonObject;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;

/**
 * 保持原始排版的OCR到Word转换器
 * 直接调用FastAPI服务并生成保持原始排版的Word文档
 */
public class PreserveLayoutOCRToWord {
    
    private static final String SERVICE_URL = "http://localhost:8000/ocr";
    
    /**
     * OCR结果项
     */
    static class OCRResultItem {
        String text;
        float confidence;
        int[] position; // [x, y] coordinates
        
        @Override
        public String toString() {
            return String.format("'%s' (置信度: %.3f, 位置: [%d, %d])", text, confidence, 
                position != null && position.length > 0 ? position[0] : 0,
                position != null && position.length > 1 ? position[1] : 0);
        }
    }
    
    /**
     * OCR响应
     */
    static class OCRResponse {
        boolean success;
        OCRResultItem[] results;
        int count;
        String error;
    }
    
    /**
     * 通过HTTP上传文件进行OCR识别并保存为保持原始排版的Word文档
     * @param imagePath 图像文件路径
     * @param outputPath Word文档输出路径
     */
    public static void ocrToFileUploadAndSaveToWord(String imagePath, String outputPath) {
        try {
            // 获取OCR结果
            String jsonResponse = ocrWithFileUpload(imagePath);
            
            // 保存为保持原始排版的Word文档
            saveOCRResultPreserveLayoutToWord(jsonResponse, imagePath, outputPath);
            
        } catch (Exception e) {
            System.err.println("OCR识别并保存为保持原始排版的Word文档时出错: " + e.getMessage());
            e.printStackTrace();
        }
    }
    
    /**
     * 通过HTTP上传文件进行OCR识别
     * @param imagePath 图像文件路径
     * @return OCR结果的JSON字符串
     */
    public static String ocrWithFileUpload(String imagePath) {
        try {
            URL url = new URL(SERVICE_URL);
            HttpURLConnection connection = (HttpURLConnection) url.openConnection();
            
            // 设置请求方法和属性
            connection.setRequestMethod("POST");
            connection.setDoOutput(true);
            String boundary = "----WebKitFormBoundary" + System.currentTimeMillis();
            connection.setRequestProperty("Content-Type", "multipart/form-data; boundary=" + boundary);
            
            // 读取文件
            File file = new File(imagePath);
            FileInputStream fileInputStream = new FileInputStream(file);
            byte[] fileBytes = new byte[(int) file.length()];
            fileInputStream.read(fileBytes);
            fileInputStream.close();
            
            // 构建请求体
            String crlf = "\r\n";
            StringBuilder requestBody = new StringBuilder();
            requestBody.append("--").append(boundary).append(crlf);
            requestBody.append("Content-Disposition: form-data; name=\"image\"; filename=\"")
                      .append(file.getName()).append("\"").append(crlf);
            requestBody.append("Content-Type: application/octet-stream").append(crlf);
            requestBody.append(crlf);
            
            // 发送请求
            DataOutputStream dos = new DataOutputStream(connection.getOutputStream());
            dos.writeBytes(requestBody.toString());
            dos.write(fileBytes);
            dos.writeBytes(crlf);
            dos.writeBytes("--" + boundary + "--" + crlf);
            dos.flush();
            dos.close();
            
            // 读取响应
            int responseCode = connection.getResponseCode();
            BufferedReader reader;
            if (responseCode == HttpURLConnection.HTTP_OK) {
                reader = new BufferedReader(new InputStreamReader(connection.getInputStream()));
            } else {
                reader = new BufferedReader(new InputStreamReader(connection.getErrorStream()));
            }
            
            StringBuilder response = new StringBuilder();
            String line;
            while ((line = reader.readLine()) != null) {
                response.append(line);
            }
            reader.close();
            
            return response.toString();
            
        } catch (Exception e) {
            e.printStackTrace();
            return "{\"success\": false, \"error\": \"" + e.getMessage() + "\"}";
        }
    }
    
    /**
     * 将OCR结果保存为保持原始排版的Word文档
     * @param jsonResponse JSON格式的OCR结果
     * @param imagePath 图像路径
     * @param outputPath Word文档输出路径
     */
    public static void saveOCRResultPreserveLayoutToWord(String jsonResponse, String imagePath, String outputPath) {
        try {
            // 创建Word文档
            XWPFDocument document = new XWPFDocument();
            
            // 设置页面边距
            document.getDocument().getBody().addNewSectPr();
            
            // 添加标题
            XWPFParagraph title = document.createParagraph();
            title.setAlignment(ParagraphAlignment.CENTER);
            XWPFRun titleRun = title.createRun();
            titleRun.setText("OCR识别结果 (保持原始排版)");
            titleRun.setBold(true);
            titleRun.setFontSize(20);
            
            // 添加图像信息
            XWPFParagraph info = document.createParagraph();
            XWPFRun infoRun = info.createRun();
            infoRun.setText("图像路径: " + imagePath);
            infoRun.addBreak();
            infoRun.setText("识别时间: " + new java.util.Date());
            
            // 添加分隔线
            XWPFParagraph separator = document.createParagraph();
            XWPFRun separatorRun = separator.createRun();
            separatorRun.setText("=========================================");
            
            // 解析并添加OCR结果
            parseAndAddOCRResultsPreserveLayout(document, jsonResponse);
            
            // 保存文档
            FileOutputStream out = new FileOutputStream(outputPath);
            document.write(out);
            out.close();
            document.close();
            
            System.out.println("保持原始排版的Word文档已保存到: " + outputPath);
            
        } catch (Exception e) {
            System.err.println("生成保持原始排版的Word文档时出错: " + e.getMessage());
            e.printStackTrace();
        }
    }
    
    /**
     * 解析OCR结果并添加到Word文档 (保持原始排版)
     * @param document Word文档
     * @param jsonResponse JSON格式的OCR结果
     */
    private static void parseAndAddOCRResultsPreserveLayout(XWPFDocument document, String jsonResponse) {
        try {
            Gson gson = new Gson();
            JsonObject jsonObject = gson.fromJson(jsonResponse, JsonObject.class);
            
            if (jsonObject.has("success") && jsonObject.get("success").getAsBoolean()) {
                // 添加结果标题
                XWPFParagraph resultTitle = document.createParagraph();
                XWPFRun resultTitleRun = resultTitle.createRun();
                resultTitleRun.setText("识别结果 (保持原始排版):\n");
                resultTitleRun.setBold(true);
                resultTitleRun.setFontSize(14);
                
                // 解析文本项
                JsonArray results = jsonObject.getAsJsonArray("results");
                
                // 按Y坐标排序以保持垂直顺序
                java.util.List<JsonObject> sortedResults = new java.util.ArrayList<>();
                for (int i = 0; i < results.size(); i++) {
                    sortedResults.add(results.get(i).getAsJsonObject());
                }
                
                java.util.Collections.sort(sortedResults, (a, b) -> {
                    JsonArray posA = a.getAsJsonArray("position");
                    JsonArray posB = b.getAsJsonArray("position");
                    int yA = posA != null && posA.size() > 1 ? posA.get(1).getAsInt() : 0;
                    int yB = posB != null && posB.size() > 1 ? posB.get(1).getAsInt() : 0;
                    return Integer.compare(yA, yB);
                });
                
                // 按行分组
                java.util.List<java.util.List<JsonObject>> lines = groupByLines(sortedResults);
                
                // 为每行创建段落
                for (java.util.List<JsonObject> line : lines) {
                    // 按X坐标排序以保持水平顺序
                    java.util.Collections.sort(line, (a, b) -> {
                        JsonArray posA = a.getAsJsonArray("position");
                        JsonArray posB = b.getAsJsonArray("position");
                        int xA = posA != null && posA.size() > 0 ? posA.get(0).getAsInt() : 0;
                        int xB = posB != null && posB.size() > 0 ? posB.get(0).getAsInt() : 0;
                        return Integer.compare(xA, xB);
                    });
                    
                    // 创建段落
                    XWPFParagraph paragraph = document.createParagraph();
                    paragraph.setSpacingAfter(0);
                    paragraph.setSpacingBefore(0);
                    
                    // 添加文本
                    for (JsonObject item : line) {
                        String text = item.get("text").getAsString();
                        double confidence = item.get("confidence").getAsDouble();
                        
                        // 添加文本到段落
                        XWPFRun run = paragraph.createRun();
                        run.setText(text + " ");
                        
                        // 可以根据置信度设置字体样式
                        if (confidence < 0.8) {
                            run.setBold(true);
                            // 注意：设置颜色需要额外的依赖
                        }
                    }
                }
            } else {
                XWPFParagraph error = document.createParagraph();
                XWPFRun errorRun = error.createRun();
                errorRun.setText("OCR识别失败");
                errorRun.setColor("FF0000");
                
                if (jsonObject.has("error")) {
                    XWPFParagraph errorDetail = document.createParagraph();
                    XWPFRun errorDetailRun = errorDetail.createRun();
                    errorDetailRun.setText("错误信息: " + jsonObject.get("error").getAsString());
                }
            }
        } catch (Exception e) {
            System.err.println("解析OCR结果时出错: " + e.getMessage());
            e.printStackTrace();
            
            // 添加原始结果
            XWPFParagraph raw = document.createParagraph();
            XWPFRun rawRun = raw.createRun();
            rawRun.setText("原始结果:");
            rawRun.setBold(true);
            
            XWPFParagraph rawResult = document.createParagraph();
            XWPFRun rawResultRun = rawResult.createRun();
            rawResultRun.setText(jsonResponse);
            rawResultRun.setFontSize(8);
        }
    }
    
    /**
     * 按行分组结果
     * @param results 排序后的结果
     * @return 按行分组的结果
     */
    private static java.util.List<java.util.List<JsonObject>> groupByLines(java.util.List<JsonObject> results) {
        java.util.List<java.util.List<JsonObject>> lines = new java.util.ArrayList<>();
        
        if (results.isEmpty()) {
            return lines;
        }
        
        java.util.List<JsonObject> currentLine = new java.util.ArrayList<>();
        currentLine.add(results.get(0));
        
        JsonArray lastPos = results.get(0).getAsJsonArray("position");
        int lastY = lastPos != null && lastPos.size() > 1 ? lastPos.get(1).getAsInt() : 0;
        
        // 定义行高阈值 (20像素)
        int lineThreshold = 20;
        
        for (int i = 1; i < results.size(); i++) {
            JsonObject item = results.get(i);
            JsonArray pos = item.getAsJsonArray("position");
            int currentY = pos != null && pos.size() > 1 ? pos.get(1).getAsInt() : 0;
            
            // 如果Y坐标差异小于阈值，认为在同一行
            if (Math.abs(currentY - lastY) < lineThreshold) {
                currentLine.add(item);
            } else {
                // 开始新行
                lines.add(currentLine);
                currentLine = new java.util.ArrayList<>();
                currentLine.add(item);
            }
            
            lastY = currentY;
        }
        
        // 添加最后一行
        if (!currentLine.isEmpty()) {
            lines.add(currentLine);
        }
        
        return lines;
    }
    
    public static void main(String[] args) {
        String imagePath = "/Users/liuguanghua/Pictures/1.png";
        String outputPath = "preserve_layout_ocr_result.docx";
        
        System.out.println("通过HTTP服务调用PaddleOCR并保存为保持原始排版的Word文档...");
        ocrToFileUploadAndSaveToWord(imagePath, outputPath);
    }
}
