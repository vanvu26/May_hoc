# LAB 3 – PHÂN CỤM KHÁCH HÀNG

## 1. Mục tiêu

Bài thực hành áp dụng học không giám sát để phân nhóm khách hàng của cửa hàng bán lẻ dựa trên tuổi, thu nhập hằng năm và điểm chi tiêu.

## 2. Cấu trúc thư mục

- `data/`: chứa dữ liệu đầu vào.
- `src/`: chứa notebook thực hiện toàn bộ quy trình.
- `docs/`: bốn tài liệu giải thích chi tiết bằng tiếng Việt.
- `outputs/`: nơi lưu biểu đồ và bảng kết quả sau khi chạy.

## 3. Quy trình

1. Khám phá dữ liệu.
2. Kiểm tra dữ liệu thiếu và giá trị bất thường.
3. Trực quan hóa phân phối.
4. Chuẩn hóa ba đặc trưng số.
5. Thử nhiều số cụm bằng K-Means.
6. Đánh giá bằng Inertia, Silhouette, Davies-Bouldin và Calinski-Harabasz.
7. Chọn cấu hình phù hợp.
8. Phân tích tâm cụm và quy mô cụm.
9. Trực quan hóa phân khúc khách hàng.

## 4. Lưu ý

CustomerID chỉ là mã định danh nên không đưa vào mô hình. Genre được giữ để tham khảo nhưng mô hình chính sử dụng ba đặc trưng số theo yêu cầu bài thực hành.

## 5. Cách chạy

Mở `src/lab3_customer_segmentation.ipynb` bằng Visual Studio Code, chọn môi trường Python có các thư viện trong `requirements.txt`, sau đó chạy từ trên xuống dưới.

## 6. Mục tiêu thuyết trình

Thuyết trình trực tiếp trên notebook, không cần tệp trình chiếu. Cần giải thích được lý do khám phá dữ liệu, lý do chuẩn hóa, nguyên lý K-Means, cách chọn K và ý nghĩa của từng cụm.
