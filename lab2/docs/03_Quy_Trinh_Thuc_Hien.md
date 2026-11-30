# PHẦN 3 – QUY TRÌNH THỰC HIỆN

## 3.1. Tổng quan

Quy trình thực hiện của project:

```text
Load Dataset
     ↓
Validate Columns
     ↓
Convert Data Types
     ↓
Handle Missing / Invalid Values
     ↓
Feature Engineering
     ↓
Train/Test Split
     ↓
Preprocessing Pipeline
     ↓
Model Comparison
     ↓
GridSearchCV
     ↓
Evaluation
     ↓
Visualization
     ↓
Save Model
     ↓
Deployment Prediction
```

## 3.2. Bước 1 – Đọc Dataset

Code đọc:

```text
data/advertising_sales.csv
```

Sau đó kiểm tra các cột bắt buộc:

```text
TV
Radio
Newspaper
Sales
```

Nếu thiếu cột, chương trình dừng và báo lỗi.

## 3.3. Bước 2 – Chuyển kiểu dữ liệu

Các cột được chuyển sang kiểu số bằng `pd.to_numeric`.

Nếu xuất hiện dữ liệu không thể chuyển thành số, giá trị đó được chuyển thành `NaN` để pipeline xử lý tiếp.

## 3.4. Bước 3 – Xử lý Target và Feature

Nếu `Sales` bị thiếu, dòng đó bị loại bỏ vì không có target để huấn luyện.

Đối với các feature:

```text
TV
Radio
Newspaper
```

nếu có giá trị âm thì code chuyển thành `NaN`.

Các giá trị thiếu của feature sau đó được xử lý bằng Median Imputation.

## 3.5. Bước 4 – Feature Engineering

Project tạo:

```text
Total_Ad_Spend
TV_Radio_Interaction
TV_Newspaper_Interaction
Radio_Newspaper_Interaction
TV_Share
Radio_Share
Newspaper_Share
```

Tổng cộng:

```text
3 feature gốc
+
7 feature mới
=
10 feature
```

## 3.6. Bước 5 – Chia Train/Test

Dữ liệu được chia:

```text
80% → Training
20% → Testing
```

Code sử dụng:

```python
train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
```

`random_state=42` giúp kết quả có thể tái lập.

## 3.7. Bước 6 – Preprocessing Pipeline

Pipeline gồm các bước chính:

```text
SimpleImputer
      ↓
IQRClipper
      ↓
StandardScaler
      ↓
Regression Model
```

### SimpleImputer

Điền giá trị thiếu bằng median.

### IQRClipper

Giới hạn outlier theo IQR.

### StandardScaler

Chuẩn hóa feature số.

Toàn bộ preprocessing nằm trong Pipeline để tránh việc xử lý training và testing không nhất quán.

## 3.8. Bước 7 – Model Selection

Project so sánh bốn mô hình:

1. Linear Regression
2. Decision Tree Regression
3. Random Forest Regression
4. Gradient Boosting Regression

### Linear Regression

Là mô hình baseline đơn giản, giả định quan hệ gần tuyến tính giữa input và Sales.

### Decision Tree

Có khả năng học quan hệ phi tuyến bằng cách chia dữ liệu theo các điều kiện.

### Random Forest

Kết hợp nhiều Decision Tree để tạo mô hình Ensemble ổn định hơn.

### Gradient Boosting

Xây dựng nhiều cây tuần tự, trong đó các cây sau cố gắng sửa sai số của các cây trước.

## 3.9. Bước 8 – So sánh Model

Các model được train trên cùng Training Set và đánh giá trên cùng Testing Set.

Các metric:

```text
MAE
MSE
RMSE
R²
```

Kết quả được lưu tại:

```text
outputs/model_comparison.csv
```

## 3.10. Bước 9 – Hyperparameter Tuning

Hai mô hình cây được tuning:

```text
Random Forest
Gradient Boosting
```

Sử dụng:

```text
GridSearchCV
```

với:

```text
3-fold Cross-Validation
```

### Random Forest

Thử nghiệm:

```text
n_estimators
max_depth
min_samples_split
```

### Gradient Boosting

Thử nghiệm:

```text
n_estimators
learning_rate
max_depth
```

Scoring được sử dụng:

```text
neg_root_mean_squared_error
```

Do GridSearchCV tối ưu theo hướng điểm cao hơn, RMSE được đưa về dạng âm trong quá trình tìm kiếm. Khi báo cáo kết quả, RMSE được hiển thị lại ở giá trị dương.

## 3.11. Bước 10 – Chọn Model cuối

Sau khi tuning, hai model tuned được đánh giá trên Testing Set:

```text
Tuned Random Forest
Tuned Gradient Boosting
```

Trong phiên bản code hiện tại, model cuối được chọn trong nhóm **hai model tree-based đã tuning**, dựa trên **RMSE thấp hơn**.

Kết quả:

```text
Tuned Gradient Boosting
RMSE = 1.597648
```

nên đây là model cuối được lưu.

## 3.12. Bước 11 – Visualization

Project tạo ba dạng kết quả trực quan:

### Actual vs Predicted

So sánh Sales thực tế với Sales dự đoán.

File:

```text
outputs/sales_prediction_actual_vs_pred.png
```

### Residual Analysis

Phân tích phần sai số:

```text
Residual = Actual - Predicted
```

File:

```text
outputs/residual_plot.png
```

### Feature Importance

Được dùng cho model cây cuối cùng để xem feature nào đóng góp nhiều hơn.

Files:

```text
outputs/feature_importance.csv
outputs/feature_importance.png
```

## 3.13. Bước 12 – Lưu Model

Model cuối được lưu:

```text
models/sales_model.pkl
```

Nhờ đó có thể sử dụng lại model mà không cần huấn luyện từ đầu.

## 3.14. Bước 13 – Deployment Demo

Project có một tình huống demo:

```text
TV = 200
Radio = 30
Newspaper = 20
```

Model hiện tại dự đoán:

```text
Predicted Sales ≈ 16.00
```

Đây là ví dụ minh họa cách sử dụng model sau khi training.

## 3.15. Tóm tắt

```text
Data
 ↓
Cleaning
 ↓
Feature Engineering
 ↓
Train/Test Split
 ↓
Preprocessing
 ↓
4 Models Comparison
 ↓
GridSearchCV
 ↓
Tuned Model Evaluation
 ↓
Visualization
 ↓
Save Model
 ↓
New Data Prediction
```
