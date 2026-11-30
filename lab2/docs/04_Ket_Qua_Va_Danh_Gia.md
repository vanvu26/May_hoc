# PHẦN 4 – KẾT QUẢ VÀ ĐÁNH GIÁ

## 4.1. Kết quả so sánh các mô hình ban đầu

Sau khi chạy trên dataset hiện tại, kết quả:

| Model | MAE | MSE | RMSE | R² |
|---|---:|---:|---:|---:|
| **Linear Regression** | **1.1097** | **1.7671** | **1.3293** | **92.01%** |
| Random Forest | 1.3535 | 2.8340 | 1.6835 | 87.19% |
| Gradient Boosting | 1.3468 | 3.0477 | 1.7458 | 86.23% |
| Decision Tree | 1.8253 | 5.2406 | 2.2892 | 76.32% |

Ở bước so sánh ban đầu, **Linear Regression có RMSE thấp nhất và R² cao nhất** trong bốn model.

Điều này cho thấy trên dataset hiện tại, quan hệ giữa các feature quảng cáo và Sales có thể được mô hình hóa khá tốt bằng một mô hình tuyến tính.

## 4.2. Kết quả Hyperparameter Tuning

Project tiếp tục tuning hai model cây bằng GridSearchCV.

### Random Forest

Best parameters:

```text
max_depth = 5
min_samples_split = 2
n_estimators = 100
```

Kết quả trên Testing Set:

```text
MAE  = 1.3706
MSE  = 2.8179
RMSE = 1.6787
R²   = 87.27%
```

### Gradient Boosting

Best parameters:

```text
learning_rate = 0.05
max_depth = 2
n_estimators = 100
```

Kết quả:

```text
MAE  = 1.2987
MSE  = 2.5525
RMSE = 1.5976
R²   = 88.47%
```

## 4.3. Model cuối cùng

Trong code hiện tại, model cuối được chọn từ **Tuned Random Forest** và **Tuned Gradient Boosting**.

So sánh:

| Model | RMSE | R² |
|---|---:|---:|
| Tuned Random Forest | 1.6787 | 87.27% |
| **Tuned Gradient Boosting** | **1.5976** | **88.47%** |

Vì RMSE thấp hơn, **Tuned Gradient Boosting** được chọn làm model cuối.

Model được lưu tại:

```text
models/sales_model.pkl
```

### Lưu ý quan trọng khi vấn đáp

Nếu cô hỏi:

> “Model nào tốt nhất trong toàn bộ các model?”

Cần phân biệt:

- Nếu xét **bốn model trước tuning**, Linear Regression tốt nhất với RMSE = **1.3293**.
- Nếu xét **nhóm model tree-based sau tuning**, Tuned Gradient Boosting tốt nhất với RMSE = **1.5976**.
- **Code hiện tại chọn Tuned Gradient Boosting làm final model**, vì bước cuối chỉ so sánh hai model tree-based đã tuning.

Không nên nói “Gradient Boosting tốt nhất tuyệt đối” mà không giải thích phạm vi so sánh.

## 4.4. Ý nghĩa các Metric

### MAE

MAE là sai số tuyệt đối trung bình:

```text
MAE = Mean(|Actual - Predicted|)
```

MAE càng thấp càng tốt.

Với Tuned Gradient Boosting:

```text
MAE = 1.2987
```

Có thể hiểu đơn giản rằng sai số tuyệt đối trung bình của dự đoán vào khoảng 1.30 đơn vị Sales trên tập test.

### MSE

MSE là trung bình bình phương sai số:

```text
MSE = Mean((Actual - Predicted)²)
```

MSE phạt mạnh những sai số lớn.

Tuned Gradient Boosting:

```text
MSE = 2.5525
```

### RMSE

RMSE:

```text
RMSE = √MSE
```

Tuned Gradient Boosting:

```text
RMSE = 1.5976
```

RMSE thấp hơn nghĩa là dự đoán gần giá trị thực tế hơn theo tiêu chí này.

### R²

R² đo mức độ mô hình giải thích được biến thiên của Sales.

Tuned Gradient Boosting:

```text
R² = 0.8847
≈ 88.47%
```

Điều này cho thấy mô hình giải thích được khoảng 88.47% biến thiên của target trên tập test theo cách đo R².

## 4.5. Feature Importance

Feature importance của model cây cuối cho thấy các feature nổi bật gồm:

| Feature | Importance |
|---|---:|
| Total_Ad_Spend | 0.6187 |
| TV | 0.2039 |
| TV_Radio_Interaction | 0.1456 |
| Radio_Newspaper_Interaction | 0.0100 |
| Radio | 0.0081 |

`Total_Ad_Spend` có importance lớn nhất trong kết quả hiện tại.

Điều này cho thấy tổng chi phí quảng cáo là một feature rất quan trọng đối với dự đoán của model.

`TV` cũng có mức importance tương đối cao.

## 4.6. Actual vs Predicted

Biểu đồ:

```text
outputs/sales_prediction_actual_vs_pred.png
```

so sánh:

```text
Actual Sales
vs
Predicted Sales
```

Nếu điểm dự đoán nằm gần đường tham chiếu:

```text
Predicted = Actual
```

thì model dự đoán tốt hơn.

Biểu đồ giúp quan sát trực quan những điểm mà model dự đoán lệch nhiều so với giá trị thực.

## 4.7. Residual Analysis

Residual được tính:

```text
Residual = Actual - Predicted
```

File:

```text
outputs/residual_plot.png
```

Biểu đồ residual giúp xem sai số của model có phân bố bất thường hay không.

Nếu residual tập trung quanh 0 và không tạo ra pattern rõ ràng, đó thường là dấu hiệu tích cực.

## 4.8. Đánh giá ưu điểm

### Ưu điểm 1 – Có nhiều model để so sánh

Project không chỉ sử dụng một thuật toán mà thử:

```text
Linear Regression
Decision Tree
Random Forest
Gradient Boosting
```

### Ưu điểm 2 – Có Feature Engineering

Từ ba biến ban đầu, project tạo thêm các feature về:

- Tổng ngân sách.
- Interaction.
- Tỷ trọng ngân sách.

### Ưu điểm 3 – Có Hyperparameter Tuning

`GridSearchCV` giúp tìm cấu hình phù hợp thay vì chọn tham số hoàn toàn thủ công.

### Ưu điểm 4 – Có nhiều metric

Project sử dụng:

```text
MAE
MSE
RMSE
R²
```

nên đánh giá không phụ thuộc vào một metric duy nhất.

### Ưu điểm 5 – Có phân tích trực quan

Có:

- Actual vs Predicted.
- Residual Plot.
- Feature Importance.

## 4.9. Hạn chế

### Dataset nhỏ

Dataset chỉ có:

```text
200 dòng
```

nên khả năng tổng quát hóa ra dữ liệu thực tế lớn hơn cần được kiểm tra thêm.

### Thiếu thông tin e-commerce

Dataset không có:

```text
Customer
Product Category
Purchase History
Season
Holiday
Time
```

nên chưa thể thực hiện các phân tích chuyên sâu về khách hàng và mùa vụ.

### Chưa phải Time Series Forecasting

Không có cột thời gian nên project chưa thực hiện:

```text
ARIMA
Prophet
Time Series Forecasting
```

### Final model không phải model có điểm test thấp nhất tuyệt đối

Linear Regression có RMSE = **1.3293**, thấp hơn Tuned Gradient Boosting = **1.5976**.

Tuy nhiên code hiện tại chọn final model trong nhóm hai tree-based model đã tuning. Đây là một điểm cần hiểu rõ để tránh trả lời sai khi vấn đáp.

## 4.10. Hướng phát triển

Có thể cải thiện project bằng:

1. Bổ sung dataset lớn hơn.
2. Thêm dữ liệu theo thời gian.
3. Bổ sung thông tin sản phẩm.
4. Bổ sung thông tin khách hàng.
5. Thêm lịch sử mua hàng.
6. Bổ sung mùa vụ và ngày lễ.
7. So sánh final model với Linear Regression sau tuning.
8. Thử thêm XGBoost hoặc các Ensemble model khác nếu môn học cho phép.
9. Xây dựng giao diện nhập ngân sách quảng cáo.
10. Triển khai thành web application.

## 4.11. Kết luận

Kết quả cho thấy các model đều có khả năng dự đoán Sales ở mức khá tốt trên dataset hiện tại.

Trong bốn model ban đầu:

```text
Linear Regression
RMSE = 1.3293
R² = 92.01%
```

là model có kết quả tốt nhất.

Sau khi tuning nhóm tree-based model:

```text
Tuned Gradient Boosting
RMSE = 1.5976
R² = 88.47%
```

được chọn làm **final model theo logic hiện tại của code**.

Điểm quan trọng của Practice 2 không chỉ là điểm số, mà còn là toàn bộ quy trình:

```text
Data Preparation
→ Feature Engineering
→ Model Selection
→ Hyperparameter Tuning
→ Evaluation
→ Visualization
→ Deployment
```
