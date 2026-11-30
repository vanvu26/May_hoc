# PHẦN 5: HƯỚNG DẪN SỬ DỤNG

## 5.1. Giới thiệu

Project được xây dựng bằng Python và sử dụng các thư viện phổ biến trong Machine Learning và xử lý dữ liệu.

Mục đích của chương trình là:

1. Đọc dataset email.
2. Làm sạch dữ liệu.
3. Chuyển đổi email thành đặc trưng TF-IDF.
4. Huấn luyện mô hình Multinomial Naive Bayes.
5. Tìm hyperparameter tốt bằng GridSearchCV.
6. Đánh giá model.
7. Lưu model.
8. Dự đoán một email mới là Spam hoặc Not Spam.

## 5.2. Yêu cầu môi trường

Để chạy project, cần cài đặt:

- Python 3.x
- Pandas
- Scikit-learn
- Joblib
- Matplotlib
- Seaborn

Các thư viện được liệt kê trong file:

```text
requirements.txt
```

Có thể cài toàn bộ thư viện bằng:

```bash
pip install -r requirements.txt
```

## 5.3. Cấu trúc thư mục

Project có cấu trúc chính:

```text
BAI_TAP_SPAM_CLASSIFICATION/
│
├── Data/
│   ├── emails.csv
│   └── spam_old.csv
│
├── Docs/
│   ├── 01_Tong_Quan_Va_Muc_Tieu.md
│   ├── 02_Tong_Quan_Du_Lieu.md
│   ├── 03_Quy_Trinh_Thuc_Hien.md
│   ├── 04_Ket_Qua_Va_Danh_Gia.md
│   └── 05_Huong_Dan_Su_Dung.md
│
├── models/
│   ├── spam_pipeline.pkl
│   └── backup_old/
│
├── outputs/
│   ├── spam_confusion_matrix_fixed.png
│   └── backup_old/
│
└── src/
    ├── main.py
    └── main_original.py
```

Trong đó:

### `Data/`

Chứa dataset.

File chính:

```text
emails.csv
```

File `spam_old.csv` được giữ lại để tham khảo hoặc backup, không phải dataset chính hiện tại.

### `Docs/`

Chứa tài liệu giải thích project.

### `models/`

Chứa model đã được huấn luyện.

### `outputs/`

Chứa hình ảnh và kết quả đầu ra, ví dụ Confusion Matrix.

### `src/`

Chứa source code.

File chính:

```text
main.py
```

## 5.4. Chuẩn bị Dataset

Dataset chính phải được đặt tại:

```text
Data/emails.csv
```

Dataset cần có đúng hai cột:

```text
text
spam
```

Ví dụ:

```text
text                                      spam
-----------------------------------------------
"Congratulations! You won..."             1
"Please send me the report..."             0
```

Trong đó:

```text
0 = Not Spam
1 = Spam
```

Nếu thay dataset khác, cần đảm bảo tên cột và kiểu dữ liệu tương ứng.

## 5.5. Chạy chương trình

Mở Terminal tại thư mục project.

Có thể chạy:

```bash
python src/main.py
```

Nếu sử dụng VS Code:

1. Mở thư mục project.
2. Mở file `src/main.py`.
3. Kiểm tra Python Interpreter.
4. Mở Terminal.
5. Chạy:

```bash
python src/main.py
```

## 5.6. Những gì chương trình thực hiện khi chạy

Sau khi chạy, chương trình thực hiện lần lượt:

```text
Đọc emails.csv
      ↓
Kiểm tra dữ liệu
      ↓
Làm sạch email
      ↓
Loại bỏ duplicate
      ↓
Chia train/test
      ↓
TF-IDF
      ↓
GridSearchCV
      ↓
Multinomial Naive Bayes
      ↓
Đánh giá
      ↓
Lưu model
      ↓
Dự đoán email mới
```

Người dùng không cần tự thực hiện từng bước bằng tay.

## 5.7. Kết quả mong đợi

Chương trình sẽ hiển thị các thông tin như:

- Số lượng dữ liệu.
- Số lượng dữ liệu sau khi loại duplicate.
- Best parameters.
- Cross-validation score.
- Accuracy.
- Classification report.
- Precision.
- Recall.
- F1-score.
- Confusion Matrix.

Kết quả thực nghiệm hiện tại của project:

```text
Accuracy:  98.82%

Spam Precision: 97.79%
Spam Recall:    97.44%
Spam F1-score:  97.61%
Macro F1-score: 98.42%
```

Best parameters:

```text
alpha = 0.1
ngram_range = (1, 2)
```

## 5.8. Chức năng dự đoán Email mới

Sau khi model được huấn luyện, project có thể nhận nội dung email mới và đưa ra dự đoán.

Quy trình:

```text
Email mới
   ↓
Cleaning
   ↓
TF-IDF
   ↓
Model
   ↓
Prediction
```

Kết quả cuối cùng sẽ thuộc một trong hai lớp:

```text
SPAM
NOT SPAM
```

Ví dụ một email chứa nội dung có tính chất quảng cáo hoặc dụ người dùng nhấp vào liên kết có thể được model đánh giá là Spam.

Ngược lại, một email thông thường có thể được phân loại là Not Spam.

## 5.9. Model được lưu lại

Sau khi huấn luyện, pipeline được lưu bằng `joblib`.

File:

```text
models/spam_pipeline.pkl
```

Việc lưu pipeline giúp giữ cả:

```text
TF-IDF Vectorizer
+
Multinomial Naive Bayes
```

Nhờ vậy có thể sử dụng lại model mà không cần huấn luyện lại từ đầu.

## 5.10. Confusion Matrix

Hình Confusion Matrix được tạo trong thư mục:

```text
outputs/
```

Confusion Matrix giúp quan sát trực quan số lượng:

- True Negative
- False Positive
- False Negative
- True Positive

Đây là công cụ quan trọng để giải thích model sai ở đâu, đặc biệt đối với bài toán Spam Filtering.

## 5.11. Các lỗi thường gặp

### Lỗi không tìm thấy Dataset

Nếu xuất hiện lỗi liên quan đến file `emails.csv`, kiểm tra:

```text
Data/emails.csv
```

có tồn tại hay không.

### Lỗi sai tên cột

Dataset cần có:

```text
text
spam
```

Nếu tên cột khác, code phải được chỉnh lại.

### Lỗi thiếu thư viện

Chạy:

```bash
pip install -r requirements.txt
```

hoặc cài từng thư viện cần thiết.

### Chạy sai thư mục

Nên chạy lệnh từ thư mục gốc của project:

```bash
python src/main.py
```

Không nên chạy khi đang đứng trong thư mục `src` nếu code đang sử dụng đường dẫn tương đối theo thư mục gốc.

## 5.12. Lưu ý khi thay Dataset

Nếu nhóm thay dataset mới, cần kiểm tra:

1. Có cột text hay không.
2. Có cột label hay không.
3. Nhãn Spam/Not Spam có rõ ràng không.
4. Có dữ liệu trống không.
5. Có duplicate không.
6. Số lượng Spam và Not Spam có hợp lý không.

Không nên chỉ thay file CSV mà không kiểm tra cấu trúc dữ liệu.

## 5.13. Quy trình chạy Demo khi vấn đáp

Khi cần trình bày trực tiếp với giảng viên, có thể giải thích theo thứ tự:

### Bước 1

Mở:

```text
Data/emails.csv
```

và cho thấy dataset gồm:

```text
text
spam
```

### Bước 2

Mở:

```text
src/main.py
```

giải thích quá trình:

```text
Cleaning
→ TF-IDF
→ Train/Test Split
→ Naive Bayes
→ GridSearchCV
→ Evaluation
```

### Bước 3

Chạy chương trình.

### Bước 4

Cho giảng viên xem:

```text
Accuracy
Precision
Recall
F1-score
Confusion Matrix
```

### Bước 5

Nếu chương trình hỗ trợ nhập email mới, nhập một email mẫu.

Model sẽ trả về:

```text
Spam
```

hoặc:

```text
Not Spam
```

## 5.14. Tóm tắt để ghi nhớ khi vấn đáp

Có thể nhớ ngắn gọn quy trình bằng câu:

**“Làm sạch dữ liệu → TF-IDF để biến text thành số → chia train/test → dùng Multinomial Naive Bayes để train → GridSearchCV tìm tham số tốt → đánh giá bằng Accuracy, Precision, Recall, F1 và Confusion Matrix → dùng model để dự đoán email mới.”**

Đây là quy trình cốt lõi của project và cũng là phần quan trọng nhất cần nắm khi trình bày.

## 5.15. Kết luận

Project được thiết kế để có thể chạy tương đối đơn giản từ dataset đến model và dự đoán email mới.

Người sử dụng chỉ cần:

1. Chuẩn bị Python và thư viện.
2. Đặt `emails.csv` đúng vị trí.
3. Chạy `src/main.py`.
4. Xem kết quả đánh giá.
5. Kiểm tra Confusion Matrix.
6. Thử dự đoán email mới.

Cấu trúc này giúp tách rõ dữ liệu, source code, model, output và tài liệu, thuận tiện cho việc phát triển cũng như trình bày project.
