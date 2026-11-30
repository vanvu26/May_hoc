# PRACTICE 2 – PREDICTING PRODUCT SALES

## 1. Mục tiêu

Xây dựng mô hình Regression để dự đoán `Sales` từ chi phí quảng cáo trên TV, Radio và Newspaper.

## 2. Dataset thực tế

File:

```text
data/advertising_sales.csv
```

Dataset có 200 dòng và 4 cột:

```text
TV
Radio
Newspaper
Sales
```

`Sales` là target.

## 3. Các bước đã triển khai

### Data Preparation
- Kiểm tra cột bắt buộc.
- Chuyển dữ liệu sang numeric.
- Xử lý target bị thiếu.
- Xử lý feature âm.
- Median Imputation.
- IQR Outlier Capping.
- StandardScaler.
- Train/Test Split 80/20.

### Feature Engineering
- Total_Ad_Spend.
- TV_Radio_Interaction.
- TV_Newspaper_Interaction.
- Radio_Newspaper_Interaction.
- TV_Share.
- Radio_Share.
- Newspaper_Share.

### Model
- Linear Regression.
- Decision Tree Regression.
- Random Forest Regression.
- Gradient Boosting Regression.

### Hyperparameter Tuning
- GridSearchCV.
- 3-fold Cross-Validation.
- Tuning Random Forest và Gradient Boosting.

### Evaluation
- MAE.
- MSE.
- RMSE.
- R².
- Actual vs Predicted.
- Residual Analysis.
- Feature Importance.

### Deployment
- Lưu model tại `models/sales_model.pkl`.
- Demo dự đoán với TV=200, Radio=30, Newspaper=20.

## 4. Kết quả chính

Bốn model ban đầu:

| Model | RMSE | R² |
|---|---:|---:|
| Linear Regression | 1.3293 | 92.01% |
| Random Forest | 1.6835 | 87.19% |
| Gradient Boosting | 1.7458 | 86.23% |
| Decision Tree | 2.2892 | 76.32% |

Sau tuning:

| Model | RMSE | R² |
|---|---:|---:|
| Tuned Random Forest | 1.6787 | 87.27% |
| Tuned Gradient Boosting | 1.5976 | 88.47% |

Theo logic hiện tại của code, `Tuned Gradient Boosting` được lưu làm final model.

## 5. Chạy

```bash
pip install -r requirements.txt
python src/main.py
```

## 6. Docs

```text
docs/
├── 01_Tong_Quan_Va_Muc_Tieu.md
├── 02_Tong_Quan_Du_Lieu.md
├── 03_Quy_Trinh_Thuc_Hien.md
├── 04_Ket_Qua_Va_Danh_Gia.md
└── 05_Huong_Dan_Su_Dung.md
```
