import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;
import java.util.List;
import java.util.ArrayList;
import com.google.gson.Gson;
import com.google.gson.JsonObject;
import com.google.gson.JsonArray;
import com.google.gson.JsonElement;

/**
 * PaddleOCR结果解析示例
 */
public class OCRExample {
    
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
        List<OCRResultItem> results;
        int count;
        String error;
    }
    
    /**
     * 解析OCR结果
     * @param jsonResponse JSON响应字符串
     */
    public static void parseAndDisplayResults(String jsonResponse) {
        try {
            Gson gson = new Gson();
            OCRResponse response = gson.fromJson(jsonResponse, OCRResponse.class);
            
            if (response.success) {
                System.out.println("OCR识别成功!");
                System.out.println("检测到 " + response.count + " 个文本区域:");
                System.out.println("=========================================");
                
                for (int i = 0; i < response.results.size(); i++) {
                    OCRResultItem item = response.results.get(i);
                    System.out.printf("%2d. %s%n", i + 1, item.toString());
                }
            } else {
                System.out.println("OCR识别失败: " + response.error);
            }
        } catch (Exception e) {
            System.err.println("解析结果时出错: " + e.getMessage());
            
            // 尝试简单解析
            try {
                JsonObject jsonObject = new Gson().fromJson(jsonResponse, JsonObject.class);
                if (jsonObject.has("success") && jsonObject.get("success").getAsBoolean()) {
                    JsonArray results = jsonObject.getAsJsonArray("results");
                    System.out.println("OCR识别成功!");
                    System.out.println("检测到 " + results.size() + " 个文本区域:");
                    System.out.println("=========================================");
                    
                    for (int i = 0; i < results.size(); i++) {
                        JsonObject item = results.get(i).getAsJsonObject();
                        String text = item.get("text").getAsString();
                        float confidence = item.get("confidence").getAsFloat();
                        System.out.printf("%2d. '%s' (置信度: %.3f)%n", i + 1, text, confidence);
                    }
                } else {
                    System.out.println("OCR识别失败: " + 
                        (jsonObject.has("error") ? jsonObject.get("error").getAsString() : "未知错误"));
                }
            } catch (Exception e2) {
                System.err.println("简单解析也失败了: " + e2.getMessage());
            }
        }
    }
    
    public static void main(String[] args) {
        // 这里使用之前测试的结果作为示例
        String sampleResponse = "{\"success\":true,\"results\":[{\"text\":\"全部账单\",\"confidence\":0.9994292259216309},{\"text\":\"友阿奥特莱斯\",\"confidence\":0.9980564713478088},{\"text\":\"-469.00\",\"confidence\":0.9997771382331848},{\"text\":\"当前状态\",\"confidence\":0.9996343851089478},{\"text\":\"支付成功\",\"confidence\":0.999443531036377}],\"count\":5,\"error\":null}";
        
        System.out.println("PaddleOCR结果解析示例");
        System.out.println("=====================");
        
        parseAndDisplayResults(sampleResponse);
        
        System.out.println("\n如需处理真实图像，请使用JavaOCRHttpClient类");
    }
}
