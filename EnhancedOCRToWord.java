import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;
import org.apache.poi.xwpf.usermodel.*;
import com.google.gson.Gson;
import com.google.gson.JsonObject;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;

/**
 * 增强版OCR到Word转换器
 * 直接调用FastAPI服务并生成Word文档
 */
public class EnhancedOCRToWord {
    
    private static final String SERVICE_URL = "http://localhost:8000/ocr";
    
    /**
     * OCR结果项
     */
    static class OCRResultItem {
        String text;
        float confidence;
        
        @Override
        public String toString() {
            return String.format("'%s' (置信度: %.3f)", text, confidence);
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
     * 通过HTTP上传文件进行OCR识别并保存为Word文档
     * @param imagePath 图像文件路径
     * @param outputPath Word文档输出路径
     */
    public static void ocrToFileUploadAndSaveToWord(String imagePath, String outputPath) {
        try {
            // 获取OCR结果
            String jsonResponse = ocrWithFileUpload(imagePath);
            
            // 保存为Word文档
            saveOCRResultToWord(jsonResponse, imagePath, outputPath);
            
        } catch (Exception e) {
            System.err.println("OCR识别并保存为Word文档时出错: " + e.getMessage());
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
     * 将OCR结果保存为Word文档
     * @param jsonResponse JSON格式的OCR结果
     * @param imagePath 图像路径
     * @param outputPath Word文档输出路径
     */
    public static void saveOCRResultToWord(String jsonResponse, String imagePath, String outputPath) {
        try {
            // 创建Word文档
            XWPFDocument document = new XWPFDocument();
            
            // 添加标题
            XWPFParagraph title = document.createParagraph();
            title.setAlignment(ParagraphAlignment.CENTER);
            XWPFRun titleRun = title.createRun();
            titleRun.setText("OCR识别结果");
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
            parseAndAddOCRResults(document, jsonResponse);
            
            // 保存文档
            FileOutputStream out = new FileOutputStream(outputPath);
            document.write(out);
            out.close();
            document.close();
            
            System.out.println("Word文档已保存到: " + outputPath);
            
        } catch (Exception e) {
            System.err.println("生成Word文档时出错: " + e.getMessage());
            e.printStackTrace();
        }
    }
    
    /**
     * 解析OCR结果并添加到Word文档
     * @param document Word文档
     * @param jsonResponse JSON格式的OCR结果
     */
    private static void parseAndAddOCRResults(XWPFDocument document, String jsonResponse) {
        try {
            Gson gson = new Gson();
            JsonObject jsonObject = gson.fromJson(jsonResponse, JsonObject.class);
            
            if (jsonObject.has("success") && jsonObject.get("success").getAsBoolean()) {
                // 添加结果标题
                XWPFParagraph resultTitle = document.createParagraph();
                XWPFRun resultTitleRun = resultTitle.createRun();
                resultTitleRun.setText("识别结果:");
                resultTitleRun.setBold(true);
                resultTitleRun.setFontSize(14);
                
                // 解析文本项
                JsonArray results = jsonObject.getAsJsonArray("results");
                for (int i = 0; i < results.size(); i++) {
                    JsonObject item = results.get(i).getAsJsonObject();
                    String text = item.get("text").getAsString();
                    double confidence = item.get("confidence").getAsDouble();
                    
                    // 添加到文档
                    XWPFParagraph para = document.createParagraph();
                    XWPFRun run = para.createRun();
                    run.setText(String.format("%2d. %s (置信度: %.3f)", i + 1, text, confidence));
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
    
    public static void main(String[] args) {
        String imagePath = "/Users/liuguanghua/Pictures/1.png";
        String outputPath = "enhanced_ocr_result.docx";
        
        System.out.println("通过HTTP服务调用PaddleOCR并保存为Word文档...");
        ocrToFileUploadAndSaveToWord(imagePath, outputPath);
    }
}
