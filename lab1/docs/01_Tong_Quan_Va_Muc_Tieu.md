# PHẦN 1: TỔNG QUAN VÀ MỤC TIÊU DỰ ÁN

## 1. Context & Problem Statement (Bối cảnh bài toán)
Trong thời đại công nghệ số hiện nay, thư điện tử (email) và tin nhắn thoại/văn bản là một trong những phương thức giao tiếp chính của cá nhân và doanh nghiệp. Tuy nhiên, sự gia tăng nhanh chóng của các loại thư rác (Spam) – từ các quảng cáo không mong muốn đến những chiến dịch lừa đảo (Phishing) – đang gây ra nhiều hệ lụy tiêu cực:
- Lãng phí tài nguyên lưu trữ và băng thông hệ thống.
- Làm giảm hiệu suất làm việc của người dùng khi phải xử lý các thư không quan trọng.
- Rủi ro về an toàn thông tin, nguy cơ bị đánh cắp tài khoản, dữ liệu cá nhân hoặc mã độc tấn công.

Vì vậy, việc xây dựng một hệ thống phân loại tự động có khả năng lọc bỏ thư rác ngay từ đầu là một yêu cầu cấp thiết và mang tính ứng dụng cao.

## 2. Project Objectives (Mục tiêu dự án)
Dự án được triển khai nhằm giải quyết bài toán phân loại nhị phân (Binary Classification) trong xử lý ngôn ngữ tự nhiên (NLP) với các mục tiêu cụ thể:
- **Xây dựng Pipeline xử lý tự động:** Tự động hóa toàn bộ quá trình từ làm sạch dữ liệu văn bản thô, trích xuất đặc trưng cho đến dự đoán.
- **Tối ưu hóa mô hình Machine Learning:** Sử dụng các thuật toán máy học phổ biến để phân loại văn bản thành 2 nhóm:
  1. **Spam (Thư rác):** Các nội dung quảng cáo, lừa đảo, giả mạo.
  2. **Ham / Non-spam (Thư hợp lệ):** Các nội dung trao đổi công việc, tin nhắn thông thường.
- **Đánh giá & Xuất kết quả:** Xuất các chỉ số đo lường hiệu năng chuyên sâu (Accuracy, Precision, Recall, F1-score) cùng ma trận nhầm lẫn (Confusion Matrix) để phục vụ công tác kiểm thử và cải tiến.

## 3. Real-world Applications (Ứng dụng thực tế)
Mô hình sau khi huấn luyện có thể tích hợp trực tiếp vào:
- Hệ thống lọc thư tự động của các Mail Server (như Gmail, Outlook).
- Tích hợp vào các ứng dụng nhắn tin để phát hiện tin nhắn lừa đảo tài chính.
- Hệ thống giám sát nội dung người dùng trên các nền tảng mạng xã hội.