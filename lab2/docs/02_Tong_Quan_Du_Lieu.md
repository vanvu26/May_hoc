# PHẦN 2 – TỔNG QUAN VÀ PHÂN TÍCH DỮ LIỆU

## 2.1. Dataset sử dụng

Dataset chính của project:

```text
data/advertising_sales.csv
```

Dataset có:

- **200 dòng dữ liệu**
- **4 cột**
- Không có giá trị thiếu.
- Không có dòng trùng hoàn toàn.

Cấu trúc:

| Cột | Vai trò | Ý nghĩa |
|---|---|---|
| `TV` | Feature | Chi phí quảng cáo TV |
| `Radio` | Feature | Chi phí quảng cáo Radio |
| `Newspaper` | Feature | Chi phí quảng cáo Newspaper |
| `Sales` | Target | Doanh số cần dự đoán |

## 2.2. Kích thước và thống kê cơ bản

Một số thống kê của dataset:

| Biến | Trung bình | Nhỏ nhất | Lớn nhất |
|---|---:|---:|---:|
| TV | 150.36 | 11.60 | 296.20 |
| Radio | 27.70 | 5.23 | 49.57 |
| Newspaper | 41.65 | 0.87 | 79.98 |
| Sales | 14.12 | 3.03 | 22.99 |

Các giá trị trên cho thấy các feature có thang đo khác nhau. Vì vậy trong pipeline, các feature số được xử lý bằng `StandardScaler`.

## 2.3. Kiểm tra dữ liệu thiếu

Chương trình kiểm tra dữ liệu trước khi huấn luyện.

Kết quả trên dataset hiện tại:

```text
TV          0 missing
Radio       0 missing
Newspaper   0 missing
Sales       0 missing
```

Target `Sales` không có giá trị thiếu.

Trong code, nếu dataset tương lai xuất hiện giá trị thiếu ở các feature, pipeline sẽ xử lý bằng **Median Imputation**.

## 2.4. Kiểm tra dữ liệu trùng

Dataset hiện tại không có dòng trùng hoàn toàn.

Tuy nhiên, code vẫn có các bước kiểm tra và làm sạch cần thiết để project có thể hoạt động ổn định khi dataset được thay đổi.

## 2.5. Xử lý dữ liệu không hợp lệ

Các biến:

```text
TV
Radio
Newspaper
```

đại diện cho chi phí quảng cáo nên không hợp lý nếu có giá trị âm.

Code kiểm tra các giá trị âm và chuyển chúng thành missing (`NaN`). Sau đó pipeline sẽ xử lý missing bằng median.

Điều này giúp tránh đưa giá trị bất hợp lý vào mô hình.

## 2.6. Feature Engineering

Từ ba biến quảng cáo ban đầu, project tạo thêm bảy feature.

### 2.6.1. Total_Ad_Spend

Tổng chi phí quảng cáo:

```text
Total_Ad_Spend = TV + Radio + Newspaper
```

Feature này cho biết tổng ngân sách quảng cáo.

### 2.6.2. Interaction giữa các kênh

Tạo ba feature:

```text
TV_Radio_Interaction
TV_Newspaper_Interaction
Radio_Newspaper_Interaction
```

Ví dụ:

```text
TV_Radio_Interaction = TV × Radio
```

Mục đích là giúp model có thể học được ảnh hưởng kết hợp giữa hai kênh quảng cáo.

### 2.6.3. Tỷ trọng ngân sách

Tạo:

```text
TV_Share
Radio_Share
Newspaper_Share
```

Ví dụ:

```text
TV_Share = TV / Total_Ad_Spend
```

Các feature này biểu diễn tỷ lệ ngân sách dành cho từng kênh.

## 2.7. Xử lý Outlier

Project sử dụng phương pháp **IQR (Interquartile Range)** để cap các giá trị ngoại lệ.

Công thức:

```text
IQR = Q3 - Q1

Lower Bound = Q1 - 1.5 × IQR
Upper Bound = Q3 + 1.5 × IQR
```

Các giá trị vượt quá giới hạn được đưa về ngưỡng tương ứng.

Điểm quan trọng trong code là ngưỡng IQR được học từ **Training Set**, sau đó áp dụng cho dữ liệu cần transform. Điều này giúp hạn chế Data Leakage.

## 2.8. Chuẩn hóa dữ liệu

Các feature số được chuẩn hóa bằng:

```text
StandardScaler
```

Mục đích là đưa các feature về thang đo phù hợp hơn cho quá trình học.

Việc chuẩn hóa nằm trong Pipeline nên quá trình preprocessing được thực hiện nhất quán.

## 2.9. Dataset và giới hạn thông tin

Dataset hiện tại không có:

```text
Product Category
Customer Age
Customer Gender
Customer Location
Purchase History
Season
Holiday
Time
```

Vì vậy project **không thể thực hiện Time Series Forecasting** hoặc phân tích sâu về khách hàng/mùa vụ bằng các cột này.

Nếu muốn phát triển thành hệ thống e-commerce hoàn chỉnh, cần bổ sung dataset có các thông tin tương ứng.

## 2.10. Kết luận

Dataset hiện tại nhỏ nhưng rõ ràng và phù hợp để thực hiện một bài Regression:

```text
Advertising Features → Sales
```

Sau Feature Engineering, ba feature ban đầu được mở rộng thành mười feature để model có thêm thông tin phục vụ dự đoán.
