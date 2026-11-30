# PHẦN 4: KẾT QUẢ VÀ ĐÁNH GIÁ

## 4.1. Thiết lập thực nghiệm

Thực nghiệm được thực hiện trên dataset `emails.csv`.

Sau quá trình làm sạch và loại bỏ email trùng lặp, còn:

**5.505 email**

Dữ liệu được chia theo tỷ lệ:

- **80% Training Set**
- **20% Testing Set**

Việc chia dữ liệu sử dụng `random_state=42` để kết quả có thể tái lập và `stratify=y` để duy trì tỷ lệ giữa hai lớp.

Mô hình được xây dựng dưới dạng Pipeline:

```text
TF-IDF Vectorizer
       ↓
Multinomial Naive Bayes
```

Sau đó sử dụng `GridSearchCV` để tìm hyperparameter phù hợp.

## 4.2. Cấu hình tốt nhất

Sau khi thử nghiệm các cấu hình khác nhau, Grid Search lựa chọn:

```text
ngram_range = (1, 2)
alpha = 0.1
```

Điều này có nghĩa là model sử dụng cả:

- Unigram: một từ.
- Bigram: hai từ liên tiếp.

Ví dụ:

```text
free
special offer
click here
```

Việc sử dụng cả unigram và bigram giúp model khai thác được cả từ đơn và một số cụm từ có ý nghĩa trong việc phân biệt Spam và Not Spam.

Điểm **Macro F1 trung bình trong Cross-Validation: 97,62%**.

## 4.3. Kết quả trên Testing Set

Sau khi chọn cấu hình tốt nhất và đánh giá trên tập testing, kết quả thu được:

| Metric | Kết quả |
|---|---:|
| Accuracy | **98,82%** |
| Spam Precision | **97,79%** |
| Spam Recall | **97,44%** |
| Spam F1-score | **97,61%** |
| Macro F1-score | **98,42%** |

Các kết quả trên cho thấy mô hình có khả năng phân loại Spam và Not Spam khá tốt trên testing set.

## 4.4. Accuracy

Accuracy là tỷ lệ số dự đoán đúng trên tổng số mẫu.

Kết quả:

**Accuracy = 98,82%**

Có nghĩa là trong toàn bộ email của testing set, khoảng 98,82% được mô hình phân loại đúng.

Tuy nhiên, Accuracy không nên được sử dụng một mình vì dataset có sự mất cân bằng giữa Spam và Not Spam.

## 4.5. Precision

Precision trả lời câu hỏi:

> Trong những email mà model dự đoán là Spam, có bao nhiêu email thực sự là Spam?

Kết quả đối với lớp Spam:

**Precision = 97,79%**

Điều này cho thấy khi model đánh dấu một email là Spam, phần lớn trường hợp dự đoán đó là chính xác.

Precision cao rất quan trọng trong hệ thống lọc spam vì nếu Precision thấp, nhiều email bình thường có thể bị đánh dấu nhầm thành Spam.

## 4.6. Recall

Recall trả lời câu hỏi:

> Trong tất cả email Spam thực sự, model phát hiện được bao nhiêu email?

Kết quả:

**Recall = 97,44%**

Recall cao cho thấy model có khả năng phát hiện phần lớn email Spam.

Trong bài toán spam filtering, Recall quan trọng vì nếu Recall thấp thì nhiều email spam sẽ lọt vào hộp thư của người dùng.

## 4.7. F1-score

F1-score là trung bình điều hòa của Precision và Recall.

Kết quả đối với Spam:

**F1-score = 97,61%**

F1-score cao cho thấy model đạt được sự cân bằng tốt giữa:

```text
Precision
    ↕
Recall
```

Đây là một metric quan trọng khi đánh giá bài toán phân loại Spam vì cả việc phát hiện đúng Spam và hạn chế đánh nhầm email bình thường đều quan trọng.

## 4.8. Confusion Matrix

Confusion Matrix thu được:

```text
[[822,   6],
 [  7, 266]]
```

Có thể hiểu theo dạng:

| Thực tế / Dự đoán | Not Spam | Spam |
|---|---:|---:|
| **Not Spam** | 822 | 6 |
| **Spam** | 7 | 266 |

Trong đó:

- **822**: email Not Spam được dự đoán đúng là Not Spam.
- **6**: email Not Spam nhưng bị dự đoán nhầm thành Spam.
- **7**: email Spam nhưng bị dự đoán nhầm thành Not Spam.
- **266**: email Spam được dự đoán đúng là Spam.

Như vậy, số lượng dự đoán sai khá thấp so với tổng số email trong testing set.

## 4.9. Phân tích False Positive

False Positive là trường hợp:

```text
Thực tế: Not Spam
Dự đoán: Spam
```

Trong kết quả có **6 trường hợp False Positive**.

Đây là loại lỗi đáng chú ý trong hệ thống lọc Spam vì một email bình thường có thể bị đưa vào thư mục Spam.

Ví dụ, một email công việc có thể chứa những từ như:

```text
offer
free
promotion
click
```

và model có thể hiểu nhầm rằng đây là đặc điểm của Spam.

## 4.10. Phân tích False Negative

False Negative là trường hợp:

```text
Thực tế: Spam
Dự đoán: Not Spam
```

Có **7 trường hợp False Negative**.

Đây là những email Spam bị bỏ sót.

Trong thực tế, False Negative cũng là lỗi quan trọng vì email Spam có thể lọt vào hộp thư chính của người dùng.

Một hệ thống thực tế cần cân nhắc giữa hai loại lỗi:

```text
False Positive
→ Chặn nhầm email bình thường

False Negative
→ Để lọt email Spam
```

## 4.11. Đánh giá tổng thể

Kết quả thực nghiệm cho thấy Multinomial Naive Bayes kết hợp TF-IDF hoạt động tốt trên dataset hiện tại.

Một số điểm nổi bật:

- Accuracy đạt **98,82%**.
- Precision của Spam đạt **97,79%**.
- Recall của Spam đạt **97,44%**.
- F1-score của Spam đạt **97,61%**.
- Confusion Matrix có số lượng dự đoán sai thấp.
- Grid Search giúp tìm được cấu hình phù hợp hơn thay vì chọn hyperparameter một cách tùy ý.

## 4.12. Ưu điểm của mô hình

### 1. Đơn giản

Multinomial Naive Bayes có cấu trúc đơn giản và dễ triển khai.

### 2. Phù hợp với Text Classification

Model hoạt động tốt với dữ liệu dạng text sau khi chuyển đổi bằng TF-IDF.

### 3. Tốc độ xử lý tốt

So với nhiều mô hình phức tạp hơn, Naive Bayes có tốc độ huấn luyện và dự đoán nhanh.

### 4. Có thể kết hợp với Pipeline

TF-IDF và classifier có thể được kết hợp thành một pipeline thống nhất.

### 5. Có thể mở rộng

Có thể thử nghiệm thêm Logistic Regression, SVM, Random Forest hoặc các phương pháp Ensemble để so sánh.

## 4.13. Hạn chế

Mặc dù kết quả cao, không nên kết luận rằng model đạt 98,82% trong mọi môi trường thực tế.

Một số hạn chế:

- Dataset có thể không đại diện cho toàn bộ email trong thực tế.
- Nội dung Spam thay đổi theo thời gian.
- Model chủ yếu dựa trên nội dung text.
- Một số email có thể có cách viết cố tình né bộ lọc.
- Dataset có sự mất cân bằng giữa hai lớp.
- Kết quả phụ thuộc vào chất lượng và sự đa dạng của dataset.

Do đó, Accuracy và các metric hiện tại chỉ phản ánh kết quả trên dataset và cách chia dữ liệu của project.

## 4.14. Hướng phát triển

Có thể phát triển project theo các hướng:

1. Bổ sung dataset lớn và đa dạng hơn.
2. So sánh Naive Bayes với Logistic Regression và SVM.
3. Thử nghiệm nhiều cách làm sạch text.
4. Thử nghiệm các loại n-gram khác nhau.
5. Tối ưu hyperparameter sâu hơn.
6. Xử lý class imbalance.
7. Kết hợp thêm metadata của email.
8. Xây dựng giao diện cho phép người dùng nhập hoặc dán email.
9. Đánh giá model bằng dữ liệu mới hoàn toàn chưa xuất hiện trong dataset.
10. Triển khai model thành một ứng dụng lọc email thực tế.

## 4.15. Kết luận

Thực nghiệm cho thấy quy trình:

**Cleaning → TF-IDF → Multinomial Naive Bayes → GridSearchCV → Evaluation**

có thể giải quyết tốt bài toán phân loại Spam/Not Spam trên dataset hiện tại.

Kết quả **98,82% Accuracy** cùng **97,61% F1-score đối với Spam** cho thấy mô hình có khả năng phân loại tốt trong phạm vi thực nghiệm.

Tuy nhiên, khi áp dụng vào môi trường thực tế, cần tiếp tục kiểm tra bằng dataset lớn hơn, đa dạng hơn và dữ liệu mới để đánh giá khả năng tổng quát hóa.
