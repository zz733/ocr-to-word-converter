import java.io.BufferedReader;
import java.io.DataOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Base64;

/**
 * Java调用PaddleOCR HTTP服务示例 (FastAPI版本)
 */
public class JavaOCRHttpClient {
    
    private static final String SERVICE_URL = "http://localhost:8000/ocr";
    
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
     * 通过Base64编码图像进行OCR识别 (表单方式)
     * @param imagePath 图像文件路径
     * @return OCR结果的JSON字符串
     */
    public static String ocrWithBase64Form(String imagePath) {
        try {
            // 读取并编码图像
            byte[] imageBytes = Files.readAllBytes(Paths.get(imagePath));
            String base64Image = Base64.getEncoder().encodeToString(imageBytes);
            
            URL url = new URL(SERVICE_URL);
            HttpURLConnection connection = (HttpURLConnection) url.openConnection();
            connection.setRequestMethod("POST");
            connection.setDoOutput(true);
            
            String boundary = "----WebKitFormBoundary" + System.currentTimeMillis();
            connection.setRequestProperty("Content-Type", "multipart/form-data; boundary=" + boundary);
            
            // 构建表单数据
            String crlf = "\r\n";
            StringBuilder formData = new StringBuilder();
            formData.append("--").append(boundary).append(crlf);
            formData.append("Content-Disposition: form-data; name=\"image_base64\"").append(crlf);
            formData.append("Content-Type: text/plain").append(crlf);
            formData.append(crlf);
            formData.append(base64Image).append(crlf);
            formData.append("--").append(boundary).append("--").append(crlf);
            
            // 发送请求
            try (DataOutputStream dos = new DataOutputStream(connection.getOutputStream())) {
                dos.writeBytes(formData.toString());
            }
            
            // 读取响应
            int responseCode = connection.getResponseCode();
            BufferedReader reader;
            if (responseCode == HttpURLConnection.HTTP_OK) {
                reader = new BufferedReader(new InputStreamReader(connection.getInputStream()));
            } else {
                reader = new BufferedReader(new InputStreamReader(connection.getErrorStream()));
            }
            
            StringBuilder response = new StringBuilder();
            String responseLine;
            while ((responseLine = reader.readLine()) != null) {
                response.append(responseLine.trim());
            }
            reader.close();
            
            return response.toString();
            
        } catch (Exception e) {
            e.printStackTrace();
            return "{\"success\": false, \"error\": \"" + e.getMessage() + "\"}";
        }
    }
    
    /**
     * 通过JSON请求进行OCR识别
     * @param imagePath 图像文件路径
     * @return OCR结果的JSON字符串
     */
    public static String ocrWithJson(String imagePath) {
        try {
            // 读取并编码图像
            byte[] imageBytes = Files.readAllBytes(Paths.get(imagePath));
            String base64Image = Base64.getEncoder().encodeToString(imageBytes);
            
            // 构建JSON请求
            String jsonInputString = "{\"image_base64\": \"" + base64Image + "\"}";
            
            // 发送HTTP请求
            URL url = new URL("http://localhost:8000/ocr/json");
            HttpURLConnection connection = (HttpURLConnection) url.openConnection();
            connection.setRequestMethod("POST");
            connection.setRequestProperty("Content-Type", "application/json; utf-8");
            connection.setRequestProperty("Accept", "application/json");
            connection.setDoOutput(true);
            
            // 发送请求体
            try (DataOutputStream dos = new DataOutputStream(connection.getOutputStream())) {
                dos.write(jsonInputString.getBytes("utf-8"));
            }
            
            // 读取响应
            int responseCode = connection.getResponseCode();
            BufferedReader reader;
            if (responseCode == HttpURLConnection.HTTP_OK) {
                reader = new BufferedReader(new InputStreamReader(connection.getInputStream(), "utf-8"));
            } else {
                reader = new BufferedReader(new InputStreamReader(connection.getErrorStream(), "utf-8"));
            }
            
            StringBuilder response = new StringBuilder();
            String responseLine;
            while ((responseLine = reader.readLine()) != null) {
                response.append(responseLine.trim());
            }
            reader.close();
            
            return response.toString();
            
        } catch (Exception e) {
            e.printStackTrace();
            return "{\"success\": false, \"error\": \"" + e.getMessage() + "\"}";
        }
    }
    
    public static void main(String[] args) {
        String imagePath = "/Users/liuguanghua/Pictures/1.png";
        
        System.out.println("通过HTTP服务调用PaddleOCR (FastAPI版本)...");
        
        // 方法1: 文件上传方式
        System.out.println("\n方法1: 文件上传方式");
        String result1 = ocrWithFileUpload(imagePath);
        System.out.println("响应结果:");
        System.out.println(result1);
        
        // 方法2: Base64编码表单方式
        System.out.println("\n方法2: Base64编码表单方式");
        String result2 = ocrWithBase64Form(imagePath);
        System.out.println("响应结果:");
        System.out.println(result2);
        
        // 方法3: JSON请求方式
        System.out.println("\n方法3: JSON请求方式");
        String result3 = ocrWithJson(imagePath);
        System.out.println("响应结果:");
        System.out.println(result3);
        
        // 查看API文档
        System.out.println("\nAPI文档地址: http://localhost:8000/docs");
    }
}
