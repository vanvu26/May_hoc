# PHẦN 5 – HƯỚNG DẪN SỬ DỤNG

## 5.1. Cấu trúc Project

```text
BAI_TAP_PRODUCT_SALES/
│
├── data/
│   └── advertising_sales.csv
│
├── docs/
│   ├── 01_Tong_Quan_Va_Muc_Tieu.md
│   ├── 02_Tong_Quan_Du_Lieu.md
│   ├── 03_Quy_Trinh_Thuc_Hien.md
│   ├── 04_Ket_Qua_Va_Danh_Gia.md
│   └── 05_Huong_Dan_Su_Dung.md
│
├── models/
│   └── sales_model.pkl
│
├── outputs/
│   ├── model_comparison.csv
│   ├── best_parameters.csv
│   ├── final_model_evaluation.csv
│   ├── sales_prediction_actual_vs_pred.png
│   ├── residual_plot.png
│   ├── feature_importance.csv
│   └── feature_importance.png
│
├── src/
│   └── main.py
│
├── requirements.txt
└── README.md.txt
```

## 5.2. Yêu cầu môi trường

Cần cài Python 3.x và các thư viện:

```text
pandas
numpy
matplotlib
scikit-learn
joblib
```

Có thể cài bằng:

```bash
pip install -r requirements.txt
```

## 5.3. Dataset

Dataset chính:

```text
data/advertising_sales.csv
```

Cần có:

```text
TV
Radio
Newspaper
Sales
```

Không nên tự đổi tên cột nếu chưa chỉnh code.

## 5.4. Chạy chương trình

Mở Terminal tại thư mục:

```text
BAI_TAP_PRODUCT_SALES
```

Sau đó chạy:

```bash
python src/main.py
```

Chương trình sẽ tự thực hiện:

```text
Load Data
→ Preprocess
→ Feature Engineering
→ Train/Test Split
→ Train Models
→ GridSearchCV
→ Evaluate
→ Save Outputs
```

## 5.5. Kết quả khi chạy

Chương trình tạo hoặc cập nhật các file:

```text
outputs/model_comparison.csv
outputs/best_parameters.csv
outputs/final_model_evaluation.csv
outputs/sales_prediction_actual_vs_pred.png
outputs/residual_plot.png
outputs/feature_importance.csv
outputs/feature_importance.png
```

Model cuối:

```text
models/sales_model.pkl
```

## 5.6. Cách đọc kết quả

### model_comparison.csv

Dùng để xem kết quả của bốn model ban đầu:

```text
Linear Regression
Decision Tree
Random Forest
Gradient Boosting
```

Các cột:

```text
MAE
MSE
RMSE
R2
```

### best_parameters.csv

Cho biết hyperparameter tốt nhất mà GridSearchCV tìm được cho:

```text
Random Forest
Gradient Boosting
```

### final_model_evaluation.csv

Cho biết kết quả của:

```text
Tuned Random Forest
Tuned Gradient Boosting
```

Đây là cơ sở để code chọn final model.

## 5.7. Demo dự đoán dữ liệu mới

Code có một tình huống demo:

```text
TV = 200
Radio = 30
Newspaper = 20
```

Kết quả:

```text
Predicted Sales ≈ 16.00
```

Ý nghĩa:

```text
Nếu mức chi tiêu quảng cáo là
TV = 200
Radio = 30
Newspaper = 20

→ model dự đoán Sales khoảng 16.00
```

Đây chỉ là một ví dụ minh họa cách sử dụng model, không phải kết quả cho mọi trường hợp.

## 5.8. Cách trình bày khi vấn đáp

### Câu 1: Bài này là Classification hay Regression?

Trả lời:

> Đây là Regression vì target `Sales` là giá trị số liên tục, không phải class.

### Câu 2: Feature là gì?

Trả lời:

> Feature ban đầu gồm TV, Radio và Newspaper. Sau Feature Engineering nhóm tạo thêm Total_Ad_Spend, các interaction và tỷ trọng ngân sách.

### Câu 3: Target là gì?

Trả lời:

> Target là Sales, tức doanh số cần dự đoán.

### Câu 4: Tại sao chia Train/Test?

Trả lời:

> Training Set dùng để học model, Testing Set dùng để đánh giá model trên dữ liệu model chưa dùng để học.

### Câu 5: Tại sao có GridSearchCV?

Trả lời:

> GridSearchCV dùng để thử nhiều tổ hợp hyperparameter và chọn cấu hình tốt hơn dựa trên Cross-Validation.

### Câu 6: Vì sao dùng RMSE?

Trả lời:

> RMSE đo độ lớn sai số dự đoán và có cùng đơn vị với Sales. RMSE càng thấp thì dự đoán thường càng tốt.

### Câu 7: MAE khác RMSE thế nào?

Trả lời:

> MAE lấy trung bình trị tuyệt đối của sai số, còn RMSE lấy căn của trung bình bình phương sai số nên RMSE nhạy hơn với các sai số lớn.

### Câu 8: R² là gì?

Trả lời:

> R² cho biết model giải thích được bao nhiêu phần biến thiên của target. R² càng cao thì khả năng giải thích dữ liệu càng tốt.

### Câu 9: Model cuối là gì?

Trả lời:

> Theo logic hiện tại của code, sau khi tuning Random Forest và Gradient Boosting, nhóm chọn Tuned Gradient Boosting vì RMSE thấp hơn trong hai model tree-based đã tuning.

### Câu 10: Có model nào có RMSE thấp hơn final model không?

Trả lời:

> Có. Linear Regression ở bước so sánh ban đầu có RMSE 1.3293, thấp hơn Tuned Gradient Boosting 1.5976. Tuy nhiên code hiện tại chọn final model trong nhóm hai tree-based model đã tuning.

## 5.9. Lỗi thường gặp

### Không tìm thấy dataset

Kiểm tra:

```text
data/advertising_sales.csv
```

### Thiếu thư viện

Chạy:

```bash
pip install -r requirements.txt
```

### Chạy sai thư mục

Đứng tại thư mục gốc project rồi chạy:

```bash
python src/main.py
```

### Dataset có cột khác

Code yêu cầu:

```text
TV
Radio
Newspaper
Sales
```

Nếu đổi tên cột, phải sửa code tương ứng.

## 5.10. Tóm tắt để học nhanh

Có thể nhớ bài bằng chuỗi:

```text
Data
→ Clean
→ Feature Engineering
→ Train/Test Split
→ 4 Models
→ GridSearchCV
→ MAE/MSE/RMSE/R²
→ Visualization
→ Save Model
→ Predict New Data
```

Nếu cô hỏi sâu hơn, tập trung vào:

```text
Feature Engineering
IQR
Pipeline
GridSearchCV
RMSE
R²
Residual
Feature Importance
```

## 5.11. Kết luận

Project đã có đủ các thành phần chính để chạy và trình bày:

- Dataset.
- Data Preparation.
- Feature Engineering.
- Model Selection.
- Hyperparameter Tuning.
- Evaluation.
- Visualization.
- Model Saving.
- Deployment Demo.

Cấu trúc Docs được chia thành 5 phần để dễ đọc, dễ kiểm tra và thuận tiện khi tìm nội dung trong lúc chuẩn bị vấn đáp.
