import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.File;
import java.util.ArrayList;
import java.util.List;

/**
 * Java调用PaddleOCR示例
 * 通过命令行执行Python脚本
 */
public class JavaOCRCaller {
    
    /**
     * 调用PaddleOCR进行OCR识别
     * @param imagePath 图像文件路径
     * @return OCR识别结果
     */
    public static List<OCRResult> callPaddleOCR(String imagePath) {
        List<OCRResult> results = new ArrayList<>();
        
        try {
            // 构建命令
            String[] command = {
                "python3", 
                "/Users/liuguanghua/CascadeProjects/PaddleOCR/final_chinese_ocr.py"
            };
            
            // 创建进程
            ProcessBuilder processBuilder = new ProcessBuilder(command);
            processBuilder.redirectErrorStream(true);
            Process process = processBuilder.start();
            
            // 读取输出
            BufferedReader reader = new BufferedReader(
                new InputStreamReader(process.getInputStream())
            );
            
            String line;
            boolean inResultsSection = false;
            
            while ((line = reader.readLine()) != null) {
                System.out.println(line);
                
                // 解析OCR结果
                if (line.contains("OCR Results:")) {
                    inResultsSection = true;
                    continue;
                }
                
                if (inResultsSection && line.startsWith("  ") && line.contains("Text:")) {
                    // 解析文本和置信度
                    results.add(parseOCRResult(line));
                }
            }
            
            // 等待进程结束
            int exitCode = process.waitFor();
            System.out.println("Process exited with code: " + exitCode);
            
        } catch (Exception e) {
            e.printStackTrace();
        }
        
        return results;
    }
    
    /**
     * 解析OCR结果行
     * @param line 结果行
     * @return OCRResult对象
     */
    private static OCRResult parseOCRResult(String line) {
        try {
            // 示例: "  1. Text: '全部账单' (Confidence: 0.999)"
            int textStart = line.indexOf("Text: '") + 7;
            int textEnd = line.indexOf("'", textStart);
            String text = line.substring(textStart, textEnd);
            
            int confidenceStart = line.indexOf("Confidence: ") + 12;
            int confidenceEnd = line.indexOf(")", confidenceStart);
            float confidence = Float.parseFloat(line.substring(confidenceStart, confidenceEnd));
            
            return new OCRResult(text, confidence);
        } catch (Exception e) {
            System.err.println("Failed to parse line: " + line);
            return new OCRResult("", 0.0f);
        }
    }
    
    public static void main(String[] args) {
        String imagePath = "/Users/liuguanghua/Pictures/1.png";
        
        System.out.println("调用PaddleOCR进行中文识别...");
        List<OCRResult> results = callPaddleOCR(imagePath);
        
        System.out.println("\n识别结果:");
        System.out.println("=====================");
        for (int i = 0; i < results.size(); i++) {
            OCRResult result = results.get(i);
            System.out.printf("%2d. %s (置信度: %.3f)%n", 
                i + 1, result.getText(), result.getConfidence());
        }
    }
}

/**
 * OCR结果类
 */
class OCRResult {
    private String text;
    private float confidence;
    
    public OCRResult(String text, float confidence) {
        this.text = text;
        this.confidence = confidence;
    }
    
    public String getText() {
        return text;
    }
    
    public float getConfidence() {
        return confidence;
    }
}
