import java.io.FileOutputStream;
import java.io.IOException;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;
import org.apache.poi.xwpf.usermodel.*;

/**
 * 将OCR结果转换为Word文档
 */
public class OCRToWord {
    
    /**
     * 将OCR结果保存为Word文档
     * @param imagePath 图像路径
     * @param outputPath Word文档输出路径
     */
    public static void saveOCRResultToWord(String imagePath, String outputPath) {
        try {
            // 获取OCR结果 (这里简化为直接调用HTTP客户端)
            String jsonResponse = getOCRResult(imagePath);
            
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
     * 获取OCR结果
     * @param imagePath 图像路径
     * @return JSON格式的OCR结果
     */
    private static String getOCRResult(String imagePath) {
        try {
            // 这里简化为直接返回之前测试的结果
            // 实际应用中应该调用JavaOCRHttpClient的方法
            return "{\"success\":true,\"results\":[{\"text\":\"全部账单\",\"confidence\":0.9994292259216309},{\"text\":\"友阿奥特莱斯\",\"confidence\":0.9980564713478088},{\"text\":\"-469.00\",\"confidence\":0.9997771382331848},{\"text\":\"当前状态\",\"confidence\":0.9996343851089478},{\"text\":\"支付成功\",\"confidence\":0.999443531036377},{\"text\":\"支付时间\",\"confidence\":0.9998679757118225},{\"text\":\"2023年9月9日17:20:18\",\"confidence\":0.9636075496673584},{\"text\":\"商品\",\"confidence\":0.9999316334724426},{\"text\":\"友阿奥特莱斯\",\"confidence\":0.9988760948181152},{\"text\":\"商户全称\",\"confidence\":0.9997984170913696},{\"text\":\"湖南友谊阿波罗商业股份有限公司友\",\"confidence\":0.9980981349945068},{\"text\":\"阿奥特莱斯分公司\",\"confidence\":0.9987870454788208},{\"text\":\"收单机构\",\"confidence\":0.9997724294662476},{\"text\":\"银联商务股份有限公司\",\"confidence\":0.9998182058334351},{\"text\":\"由中国银联股份有限公司提供收款清\",\"confidence\":0.999183177947998},{\"text\":\"算服务\",\"confidence\":0.9997860789299011},{\"text\":\"支付方式\",\"confidence\":0.9999340772628784},{\"text\":\"平安银行信用卡(9407)\",\"confidence\":0.9897300004959106},{\"text\":\"交易单号\",\"confidence\":0.9998446702957153},{\"text\":\"4200057851202309096793690688\",\"confidence\":0.9997906684875488},{\"text\":\"商户单号\",\"confidence\":0.9999063014984131},{\"text\":\"可在支持的商户扫码退款\",\"confidence\":0.9995130896568298},{\"text\":\"20230909183216109661372723\",\"confidence\":0.9999151825904846},{\"text\":\"账单服务\",\"confidence\":0.9994788765907288}],\"count\":24,\"error\":null}";
        } catch (Exception e) {
            System.err.println("获取OCR结果时出错: " + e.getMessage());
            return "{\"success\":false,\"error\":\"获取OCR结果失败\"}";
        }
    }
    
    /**
     * 解析OCR结果并添加到Word文档
     * @param document Word文档
     * @param jsonResponse JSON格式的OCR结果
     */
    private static void parseAndAddOCRResults(XWPFDocument document, String jsonResponse) {
        try {
            // 简化解析 (实际应用中可以使用Gson等库)
            if (jsonResponse.contains("\"success\":true")) {
                // 添加结果标题
                XWPFParagraph resultTitle = document.createParagraph();
                XWPFRun resultTitleRun = resultTitle.createRun();
                resultTitleRun.setText("识别结果:");
                resultTitleRun.setBold(true);
                resultTitleRun.setFontSize(14);
                
                // 解析文本项 (简化处理)
                String[] items = jsonResponse.split("\"text\":\"");
                int index = 1;
                
                for (int i = 1; i < items.length; i++) {
                    String item = items[i];
                    int endText = item.indexOf("\"");
                    if (endText > 0) {
                        String text = item.substring(0, endText);
                        
                        // 查找置信度
                        int confStart = item.indexOf("\"confidence\":") + 13;
                        int confEnd = item.indexOf("}", confStart);
                        if (confEnd == -1) confEnd = item.indexOf(",", confStart);
                        if (confEnd > confStart) {
                            String confStr = item.substring(confStart, confEnd);
                            double confidence = Double.parseDouble(confStr);
                            
                            // 添加到文档
                            XWPFParagraph para = document.createParagraph();
                            XWPFRun run = para.createRun();
                            run.setText(String.format("%2d. %s (置信度: %.3f)", index++, text, confidence));
                        }
                    }
                }
            } else {
                XWPFParagraph error = document.createParagraph();
                XWPFRun errorRun = error.createRun();
                errorRun.setText("OCR识别失败");
                errorRun.setColor("FF0000");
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
        String outputPath = "ocr_result.docx";
        
        System.out.println("将OCR结果保存为Word文档...");
        saveOCRResultToWord(imagePath, outputPath);
    }
}
