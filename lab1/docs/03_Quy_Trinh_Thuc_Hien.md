# PHẦN 3: QUY TRÌNH THỰC HIỆN

## 3.1. Tổng quan quy trình

Project được xây dựng dựa trên quy trình **Supervised Learning** trong Chapter 2 và các yêu cầu của Practice 1.

Toàn bộ quy trình được thực hiện theo thứ tự:

**Load Dataset → Kiểm tra dữ liệu → Làm sạch Text → Loại bỏ Duplicate → Chia Train/Test → TF-IDF → Huấn luyện Naive Bayes → Tuning Hyperparameter → Dự đoán → Đánh giá → Lưu Model → Dự đoán Email mới**

Mục tiêu của quy trình là xây dựng một mô hình có khả năng nhận nội dung của một email mới và dự đoán email đó thuộc một trong hai lớp:

```text
Spam
Not Spam
```

## 3.2. Bước 1 – Đọc Dataset

Chương trình sử dụng thư viện Pandas để đọc file:

```text
Data/emails.csv
```

Hai cột chính được sử dụng là:

```text
text
spam
```

Trong đó:

- `text` là dữ liệu đầu vào `X`.
- `spam` là nhãn mục tiêu `y`.

Mã nhãn được quy ước:

```text
0 → ham / Not Spam
1 → spam
```

Trước khi xử lý, chương trình kiểm tra sự tồn tại của các cột cần thiết. Điều này giúp hạn chế lỗi nếu người dùng đặt sai tên cột hoặc sử dụng dataset không đúng định dạng.

## 3.3. Bước 2 – Làm sạch nội dung Email

Email là dữ liệu văn bản nên thường chứa nhiều thành phần không cần thiết như URL, HTML, ký tự đặc biệt và khoảng trắng dư thừa.

Hàm làm sạch text thực hiện một số thao tác:

### Chuyển về chữ thường

Ví dụ:

```text
FREE OFFER
```

được chuyển thành:

```text
free offer
```

Việc này giúp `"FREE"` và `"free"` được xem là cùng một từ.

### Loại bỏ HTML

Một email có thể chứa các đoạn HTML. Những thành phần này thường không mang nhiều ý nghĩa cho bài toán phân loại nên được loại bỏ.

### Loại bỏ URL

Các đường dẫn website có thể tạo ra rất nhiều token khác nhau và gây nhiễu cho mô hình.

### Loại bỏ ký tự không cần thiết

Các ký tự đặc biệt không cần thiết được xử lý để giảm nhiễu.

### Chuẩn hóa khoảng trắng

Nhiều khoảng trắng liên tiếp được chuyển thành một khoảng trắng duy nhất.

## 3.4. Bước 3 – Loại bỏ Email trùng lặp

Sau khi làm sạch, chương trình loại bỏ những email có nội dung giống nhau:

```python
df = df.drop_duplicates(subset="text")
```

Đây là bước quan trọng vì nếu một email giống nhau xuất hiện ở cả training và testing thì mô hình có thể đạt điểm đánh giá không phản ánh đúng khả năng tổng quát hóa.

Sau bước này còn **5.505 email** có thể sử dụng.

## 3.5. Bước 4 – Xác định Input và Output

Sau khi làm sạch dữ liệu:

```text
X = text
y = spam
```

Trong đó:

- `X` là nội dung email.
- `y` là nhãn Spam/Not Spam.

Đây là dạng bài toán **Binary Classification** vì chỉ có hai kết quả đầu ra.

Theo Chapter 2, Classification là bài toán dự đoán một class hoặc category từ dữ liệu đã được gắn nhãn.

## 3.6. Bước 5 – Chia Training Set và Testing Set

Dataset được chia thành:

- **80% Training Set**
- **20% Testing Set**

Sử dụng:

```python
train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)
```

### Ý nghĩa của `test_size=0.20`

20% dữ liệu được giữ lại để kiểm tra mô hình sau khi huấn luyện.

### Ý nghĩa của `random_state=42`

Giúp kết quả chia dữ liệu có thể tái lập. Mỗi lần chạy chương trình với cùng dữ liệu sẽ có cách chia tương tự.

### Ý nghĩa của `stratify=y`

Giữ tỷ lệ Spam và Not Spam giữa training set và testing set gần giống với dataset ban đầu.

Điều này đặc biệt quan trọng vì dataset có sự mất cân bằng giữa hai lớp.

## 3.7. Bước 6 – TF-IDF Feature Extraction

Mô hình học máy không thể xử lý trực tiếp chuỗi text. Vì vậy cần biến đổi text thành vector số.

Project sử dụng:

```python
TfidfVectorizer()
```

TF-IDF có hai ý tưởng chính:

### Term Frequency – TF

Đo mức độ xuất hiện của một từ trong một tài liệu.

### Inverse Document Frequency – IDF

Giảm trọng số của những từ xuất hiện ở quá nhiều tài liệu.

Kết hợp hai thành phần giúp mô hình tập trung hơn vào những từ hoặc cụm từ có khả năng phân biệt giữa Spam và Not Spam.

Project thử nghiệm:

```text
ngram_range = (1,1)
```

và:

```text
ngram_range = (1,2)
```

`(1,1)` chỉ sử dụng unigram.

`(1,2)` sử dụng cả unigram và bigram.

Ví dụ:

```text
free
special offer
click here
```

Việc sử dụng bigram có thể giúp mô hình hiểu thêm ngữ cảnh của các cụm từ.

## 3.8. Bước 7 – Xây dựng Pipeline

Project sử dụng Pipeline để kết hợp:

```text
TF-IDF
   ↓
Multinomial Naive Bayes
```

Điều này giúp quá trình biến đổi dữ liệu và huấn luyện mô hình được quản lý thống nhất.

Pipeline cũng hạn chế nguy cơ xử lý training và testing không nhất quán.

## 3.9. Bước 8 – Chọn mô hình Multinomial Naive Bayes

Mô hình chính được sử dụng là:

```python
MultinomialNB()
```

Naive Bayes là một thuật toán phân loại xác suất dựa trên định lý Bayes. Đối với dữ liệu văn bản, **Multinomial Naive Bayes** phù hợp với các đặc trưng liên quan đến tần suất hoặc trọng số của từ.

Ý tưởng cơ bản là tính xác suất một email thuộc từng lớp dựa trên các đặc trưng trong email.

Mô hình lựa chọn lớp có xác suất phù hợp nhất.

## 3.10. Bước 9 – Hyperparameter Tuning bằng GridSearchCV

Để tìm cấu hình tốt hơn, project sử dụng:

```python
GridSearchCV
```

Các tham số được thử nghiệm gồm:

- `alpha`
- `ngram_range`

`alpha` là tham số smoothing của Multinomial Naive Bayes.

`ngram_range` quyết định mô hình sử dụng unigram hay cả unigram và bigram.

Grid Search thử nhiều tổ hợp khác nhau, đánh giá từng tổ hợp bằng cross-validation và lựa chọn cấu hình có kết quả tốt nhất.

Cấu hình tốt nhất thu được:

```text
ngram_range = (1, 2)
alpha = 0.1
```

## 3.11. Bước 10 – Huấn luyện Model

Sau khi tìm được hyperparameter tốt nhất, model được huấn luyện trên training set.

Trong quá trình này:

```text
Training Email
      ↓
TF-IDF
      ↓
Feature Vector
      ↓
Multinomial Naive Bayes
      ↓
Learn patterns
```

Mô hình tìm kiếm các đặc điểm liên quan đến hai lớp Spam và Not Spam.

## 3.12. Bước 11 – Dự đoán

Sau khi training, model được dùng để dự đoán các email trong testing set:

```python
model.predict(X_test)
```

Kết quả dự đoán được so sánh với nhãn thật `y_test`.

Ngoài ra, project còn có chức năng nhập một email mới để mô hình dự đoán:

```text
Input Email
    ↓
Cleaning
    ↓
TF-IDF
    ↓
Naive Bayes
    ↓
Spam / Not Spam
```

## 3.13. Bước 12 – Đánh giá Model

Project sử dụng các metric:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

Các metric này được dùng cùng nhau để đánh giá toàn diện hơn thay vì chỉ dựa vào Accuracy.

## 3.14. Bước 13 – Lưu Model

Sau khi huấn luyện xong, Pipeline được lưu bằng `joblib`.

Việc lưu model giúp có thể sử dụng lại model đã train mà không cần huấn luyện từ đầu mỗi lần chạy chương trình.

File model được lưu trong thư mục:

```text
models/
```

## 3.15. Tổng kết Workflow

Toàn bộ quá trình có thể tóm tắt:

```text
emails.csv
    ↓
Kiểm tra dữ liệu
    ↓
Clean Email Text
    ↓
Remove Duplicates
    ↓
Train/Test Split
    ↓
TF-IDF
    ↓
Multinomial Naive Bayes
    ↓
GridSearchCV
    ↓
Best Model
    ↓
Prediction
    ↓
Accuracy / Precision / Recall / F1
    ↓
Confusion Matrix
    ↓
Save Model
    ↓
Predict New Email
```

Quy trình này bám sát nội dung Supervised Learning trong Chapter 2 và workflow của Practice 1.
