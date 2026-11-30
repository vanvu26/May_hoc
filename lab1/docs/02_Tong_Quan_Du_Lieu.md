# PHẦN 2: TỔNG QUAN DỮ LIỆU

## 2.1. Giới thiệu về Dataset

Dataset được sử dụng trong bài toán là file `emails.csv`. Đây là tập dữ liệu gồm các email đã được gắn nhãn để phục vụ bài toán **phân loại nhị phân (Binary Classification)**, với hai lớp:

- **Not Spam (Ham):** email bình thường, không phải thư rác.
- **Spam:** email được xác định là thư rác.

Mỗi dòng trong dataset tương ứng với một email. Dataset có hai cột chính:

- `text`: chứa nội dung văn bản của email, bao gồm tiêu đề và phần nội dung khi thông tin đó có trong dữ liệu.
- `spam`: nhãn của email, trong đó `0` biểu thị email bình thường và `1` biểu thị email spam.

Cấu trúc này phù hợp với yêu cầu của Practice 1 vì dữ liệu ban đầu vẫn ở dạng văn bản. Từ nội dung văn bản, chương trình có thể thực hiện tiền xử lý và chuyển đổi thành các đặc trưng số bằng phương pháp **TF-IDF**, sau đó đưa vào mô hình học máy để phân loại.

## 2.2. Kích thước Dataset

Dataset ban đầu có:

- **5.728 email**
- **2 cột**
- Không có giá trị bị thiếu trong hai trường chính.
- Có một số email bị trùng nội dung, vì vậy chương trình thực hiện loại bỏ dữ liệu trùng trước khi huấn luyện.

Phân bố ban đầu của hai lớp:

| Lớp | Nhãn | Số lượng | Tỷ lệ |
|---|---:|---:|---:|
| Not Spam (Ham) | 0 | 4.360 | 76,12% |
| Spam | 1 | 1.368 | 23,88% |
| **Tổng cộng** | | **5.728** | **100%** |

Có thể nhận thấy số lượng email Not Spam lớn hơn số lượng email Spam. Đây là một dạng **class imbalance (mất cân bằng lớp)** ở mức vừa phải. Vì vậy, khi chia dữ liệu thành tập huấn luyện và kiểm tra, chương trình sử dụng `stratify` để giữ tỷ lệ giữa hai lớp tương đối ổn định.

## 2.3. Xử lý dữ liệu trùng lặp

Dataset ban đầu có một số email có nội dung trùng nhau. Nếu giữ nguyên các bản sao, một nội dung giống nhau có thể xuất hiện ở cả tập training và tập testing. Điều này có thể khiến kết quả đánh giá cao hơn thực tế vì mô hình đã nhìn thấy nội dung tương tự trong quá trình huấn luyện.

Do đó, chương trình thực hiện loại bỏ các email trùng nhau dựa trên nội dung đã làm sạch:

```python
df = df.drop_duplicates(subset="text")
```

Sau bước xử lý dữ liệu trùng và làm sạch, dataset còn **5.505 email có thể sử dụng** cho quá trình huấn luyện và đánh giá.

Phân bố cuối cùng:

- Not Spam: **4.138 email**
- Spam: **1.367 email**
- Tổng cộng: **5.505 email**

Việc loại bỏ dữ liệu trùng giúp kết quả đánh giá phản ánh khả năng tổng quát hóa của mô hình tốt hơn.

## 2.4. Ý nghĩa của hai lớp dữ liệu

### Not Spam – Ham

Đây là các email bình thường, chẳng hạn như email trao đổi công việc, thông báo, nội dung liên lạc hoặc những email không có đặc điểm của thư rác.

Trong chương trình:

```text
0 → ham
```

### Spam

Đây là những email có đặc điểm của thư rác, chẳng hạn như quảng cáo không mong muốn, lời mời đáng ngờ, nội dung mang tính dụ dỗ hoặc những thông điệp có khả năng liên quan đến hành vi lừa đảo.

Trong chương trình:

```text
1 → spam
```

Bài toán cần học một hàm ánh xạ từ nội dung email `X` sang nhãn `Y`:

```text
X = nội dung email
Y = Spam hoặc Not Spam
```

Đây chính là bài toán **Supervised Learning**, vì dữ liệu huấn luyện đã có sẵn nhãn đúng.

## 2.5. Tiền xử lý dữ liệu văn bản

Dữ liệu email là dữ liệu dạng text nên không thể đưa trực tiếp vào mô hình Naive Bayes dưới dạng chuỗi ký tự. Trước tiên cần thực hiện tiền xử lý.

Các bước chính gồm:

1. Chuyển toàn bộ chữ về chữ thường.
2. Loại bỏ hoặc xử lý HTML.
3. Loại bỏ URL.
4. Loại bỏ các ký tự không cần thiết.
5. Chuẩn hóa khoảng trắng.
6. Loại bỏ những nội dung trùng lặp.

Mục đích của bước này là giảm nhiễu và tạo ra biểu diễn văn bản nhất quán hơn.

## 2.6. Chuyển đổi Text thành đặc trưng bằng TF-IDF

Sau khi làm sạch, nội dung email được chuyển thành vector số bằng **TF-IDF (Term Frequency – Inverse Document Frequency)**.

TF-IDF đánh giá mức độ quan trọng của một từ trong một email so với toàn bộ tập email.

Có thể hiểu đơn giản:

- Một từ xuất hiện nhiều lần trong một email sẽ có mức độ quan trọng cao hơn đối với email đó.
- Một từ xuất hiện trong hầu hết các email sẽ ít có khả năng giúp phân biệt Spam và Not Spam, vì vậy trọng số của nó sẽ thấp hơn.

Trong project, `TfidfVectorizer` được sử dụng để thực hiện bước này.

Ngoài unigram (một từ), chương trình còn thử nghiệm **bigram (hai từ liên tiếp)**. Ví dụ:

```text
"free"
"special offer"
"click here"
```

Các cụm từ như `"click here"` có thể cung cấp thông tin phân loại tốt hơn so với việc chỉ xét từng từ riêng lẻ.

## 2.7. Đặc điểm của Dataset

Dataset có một số đặc điểm quan trọng:

### Kích thước

Với hơn 5.000 email sau xử lý, dataset đủ lớn để thực hiện một bài thực hành phân loại văn bản ở quy mô sinh viên.

### Chất lượng

Các email có nhãn Spam/Not Spam rõ ràng và không có giá trị thiếu trong các trường chính.

### Đa dạng

Nội dung email có nhiều dạng khác nhau. Sự đa dạng này giúp mô hình học được nhiều đặc điểm hơn thay vì chỉ ghi nhớ một số câu cố định.

### Mất cân bằng lớp

Not Spam chiếm tỷ lệ cao hơn Spam. Vì vậy, chỉ sử dụng Accuracy sẽ chưa đủ để đánh giá toàn diện. Cần xem thêm Precision, Recall và F1-score, đặc biệt đối với lớp Spam.

## 2.8. Hạn chế của Dataset

Mặc dù dataset phù hợp với bài thực hành, vẫn có một số hạn chế:

- Dataset không đại diện hoàn toàn cho tất cả email trong thực tế.
- Một số đặc điểm của email hiện đại có thể chưa được thể hiện đầy đủ.
- Nội dung spam có thể thay đổi theo thời gian.
- Dataset có sự mất cân bằng giữa Spam và Not Spam.
- Việc chỉ sử dụng nội dung văn bản chưa khai thác đầy đủ các thông tin khác như địa chỉ người gửi, người nhận, thời gian gửi hoặc metadata của email.

Những hạn chế này cần được đề cập khi đánh giá khả năng áp dụng mô hình vào môi trường thực tế.

## 2.9. Kết luận phần dữ liệu

Dataset `emails.csv` phù hợp với mục tiêu của Practice 1 vì có dữ liệu email dạng văn bản và nhãn Spam/Not Spam. Sau khi loại bỏ dữ liệu trùng và thực hiện tiền xử lý, tập dữ liệu còn **5.505 email** để huấn luyện và đánh giá.

Dataset này tạo điều kiện để thực hiện đầy đủ quy trình của bài toán:

**Email Text → Cleaning → TF-IDF → Classification → Evaluation**

Đây cũng là cơ sở dữ liệu chính được sử dụng trong các phần tiếp theo của project.
