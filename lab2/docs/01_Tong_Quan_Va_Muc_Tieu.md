# PRACTICE 2 – DỰ ĐOÁN DOANH SỐ SẢN PHẨM

## 1. Tổng quan bài toán

Practice 2 tập trung vào bài toán **Predicting Product Sales** – dự đoán doanh số sản phẩm dựa trên những thông tin có sẵn về hoạt động quảng cáo.

Trong project hiện tại, dataset thực tế gồm ba biến đầu vào:

- `TV`: chi phí quảng cáo trên TV.
- `Radio`: chi phí quảng cáo trên Radio.
- `Newspaper`: chi phí quảng cáo trên Newspaper.

Biến cần dự đoán là:

- `Sales`: doanh số sản phẩm.

Do `Sales` là một giá trị số liên tục nên đây là bài toán **Regression (hồi quy)**.

Có thể biểu diễn bài toán:

```text
TV
Radio
Newspaper
   ↓
Machine Learning Model
   ↓
Predicted Sales
```

## 2. Mục tiêu

Project có các mục tiêu chính:

1. Đọc và kiểm tra dataset thực tế.
2. Làm sạch dữ liệu trước khi huấn luyện.
3. Tạo thêm các feature có ý nghĩa từ dữ liệu quảng cáo.
4. Chia dữ liệu thành Training Set và Testing Set.
5. Xây dựng và so sánh nhiều mô hình Regression.
6. Tuning các mô hình cây bằng `GridSearchCV`.
7. Đánh giá mô hình bằng MAE, MSE, RMSE và R².
8. Trực quan hóa kết quả dự đoán.
9. Phân tích residual và feature importance.
10. Lưu model tốt nhất để sử dụng lại.
11. Thử dự đoán doanh số cho một tình huống quảng cáo mới.

## 3. Input và Output

### Input

Ba feature ban đầu:

```text
TV
Radio
Newspaper
```

Sau Feature Engineering, project bổ sung:

```text
Total_Ad_Spend
TV_Radio_Interaction
TV_Newspaper_Interaction
Radio_Newspaper_Interaction
TV_Share
Radio_Share
Newspaper_Share
```

Như vậy mô hình cuối cùng sử dụng **10 feature**.

### Output

Target:

```text
Sales
```

Output của model là một giá trị số biểu diễn doanh số dự đoán.

## 4. Vì sao đây là Regression?

Classification trả về một nhãn hoặc class, ví dụ:

```text
Spam / Not Spam
```

Trong khi Regression dự đoán một giá trị số liên tục.

Ở Practice 2:

```text
Input:
TV = 200
Radio = 30
Newspaper = 20

Output:
Predicted Sales ≈ 16.00
```

Do đó bài toán được giải bằng các thuật toán Regression.

## 5. Phạm vi của dataset

Đề bài Practice 2 có đề cập đến nhiều loại thông tin có thể xuất hiện trong bài toán bán hàng như thông tin sản phẩm, khách hàng, lịch sử mua hàng, chiến dịch quảng cáo, mùa vụ và ngày lễ.

Tuy nhiên, **dataset thực tế trong project chỉ có 4 cột**:

```text
TV
Radio
Newspaper
Sales
```

Vì vậy project không tự tạo những dữ liệu mà dataset không có.

Thay vào đó, nhóm tập trung vào phần phù hợp nhất với dữ liệu thực tế:

```text
Advertising Expenditure → Sales Prediction
```

Đây là điểm cần nói chính xác khi vấn đáp.

## 6. Ý nghĩa thực tế

Nếu mô hình dự đoán tốt, doanh nghiệp có thể sử dụng nó như một công cụ hỗ trợ:

- Ước lượng doanh số.
- Phân tích tác động của ngân sách quảng cáo.
- So sánh các kênh quảng cáo.
- Hỗ trợ quyết định marketing.
- Làm cơ sở cho các hệ thống dự báo bán hàng lớn hơn.

## 7. Quy trình tổng quát

```text
Dataset
   ↓
Data Preparation
   ↓
Feature Engineering
   ↓
Train/Test Split
   ↓
Model Selection
   ↓
Hyperparameter Tuning
   ↓
Model Evaluation
   ↓
Visualization
   ↓
Save Model
   ↓
Predict New Scenario
```

## 8. Kết luận

Project xây dựng một quy trình Regression tương đối đầy đủ từ dữ liệu đầu vào đến model và dự đoán dữ liệu mới.

Điểm quan trọng là toàn bộ quá trình được xây dựng dựa trên **dataset thực tế đang có**, không thêm các feature không tồn tại trong dữ liệu.
