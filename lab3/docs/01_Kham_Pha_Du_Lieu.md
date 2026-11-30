# 01 – KHÁM PHÁ VÀ PHÂN TÍCH DỮ LIỆU

## 1. Mục tiêu của bước khám phá dữ liệu

Bước đầu tiên của bài thực hành là đọc và hiểu bộ dữ liệu khách hàng trước khi áp dụng thuật
toán phân cụm. Vì đây là bài học không giám sát, dữ liệu không có cột nhãn mục tiêu dùng để
huấn luyện theo kiểu dự đoán.

Mục tiêu của khám phá dữ liệu là xác định dữ liệu có bao nhiêu mẫu, bao nhiêu cột, mỗi cột
biểu diễn thông tin gì, kiểu dữ liệu có phù hợp hay không và các đặc trưng có phân bố như
thế nào.

Khi hiểu dữ liệu, chúng ta mới có cơ sở lựa chọn đặc trưng cho phân cụm và giải thích được
vì sao cần chuẩn hóa trước khi tính khoảng cách.

- Đọc dữ liệu từ thư mục dữ liệu của dự án.
- Kiểm tra kích thước và tên cột.
- Kiểm tra kiểu dữ liệu và giá trị thiếu.
- Thống kê mô tả các biến số.
- Khảo sát phân phối và giá trị bất thường.
- Trực quan hóa để tìm quy luật ban đầu.

## 2. Mô tả bộ dữ liệu khách hàng

Bộ dữ liệu Mall Customers chứa thông tin của khách hàng trong một cửa hàng bán lẻ. Mỗi dòng
tương ứng với một khách hàng và mỗi cột mô tả một thuộc tính của khách hàng đó.

Cột CustomerID là mã định danh. Mã này chỉ có tác dụng phân biệt các khách hàng và không
phản ánh mức độ giống nhau giữa hai khách hàng.

Cột Genre thể hiện giới tính. Đây là biến phân loại. Bài thực hành tập trung vào ba đặc
trưng số là Age, Annual Income (k$) và Spending Score (1-100).

Age biểu diễn tuổi. Annual Income (k$) biểu diễn thu nhập hằng năm theo đơn vị nghìn đô la.
Spending Score (1-100) là điểm chi tiêu do bộ dữ liệu cung cấp.

- Không dùng CustomerID để tính khoảng cách.
- Không xem mã khách hàng là một đặc trưng hành vi.
- Tập trung vào ba đặc trưng số được đề bài yêu cầu.
- Giữ Genre để mô tả và tham khảo khi phân tích kết quả nếu cần.

## 3. Kiểm tra kích thước và cấu trúc

Sử dụng shape để biết số dòng và số cột. Sử dụng head để nhìn trực tiếp một số dòng đầu. Sử
dụng info để kiểm tra kiểu dữ liệu và số lượng giá trị không rỗng.

Các kiểm tra này giúp phát hiện sớm những lỗi như đọc sai đường dẫn, sai tên cột, cột số bị
đọc thành chuỗi hoặc dữ liệu bị thiếu nhiều dòng.

- Hiển thị kích thước dữ liệu.
- Hiển thị một số dòng đầu và cuối.
- Hiển thị danh sách tên cột.
- Kiểm tra kiểu dữ liệu.
- Kiểm tra số lượng giá trị không rỗng.

## 4. Kiểm tra giá trị thiếu

Giá trị thiếu có thể làm sai thống kê hoặc khiến các bước chuẩn hóa và tính khoảng cách
không thực hiện được. Vì vậy cần đếm số giá trị thiếu trên từng cột trước khi phân cụm.

Nếu phát hiện dữ liệu thiếu, cách xử lý phải dựa trên ý nghĩa của biến. Có thể loại dòng
trong trường hợp phù hợp hoặc thay thế bằng giá trị thống kê, nhưng không được tự ý làm mất
dữ liệu mà không giải thích.

Với bộ dữ liệu đang sử dụng, các trường chính không có giá trị thiếu nên có thể chuyển sang
bước tiếp theo sau khi xác nhận kết quả kiểm tra.

- Dùng isnull().sum để đếm.
- Tổng hợp số lượng thiếu toàn bộ bảng.
- Không tự ý thay thế khi dữ liệu đã đầy đủ.

## 5. Thống kê mô tả

Các chỉ số trung bình, độ lệch chuẩn, nhỏ nhất, các tứ phân vị và lớn nhất giúp chúng ta
hiểu phạm vi của từng biến. Đây cũng là bằng chứng để giải thích tại sao cần chuẩn hóa.

Ví dụ, tuổi có thang giá trị khoảng vài chục, thu nhập có thể lên đến hơn một trăm nghìn đô
la theo đơn vị nghìn đô la trong dữ liệu, còn điểm chi tiêu nằm trong khoảng từ 1 đến 100.
Nếu dùng khoảng cách trực tiếp, biến có độ lớn lớn hơn có thể ảnh hưởng mạnh hơn.

- Dùng describe cho ba biến số.
- So sánh trung bình với trung vị thông qua các tứ phân vị.
- Quan sát độ lệch chuẩn để đánh giá mức phân tán.
- Ghi nhận min và max để phát hiện giá trị khó tin.

## 6. Kiểm tra phân phối

Histogram giúp quan sát dữ liệu tập trung ở vùng nào, có bị lệch hay có nhiều nhóm tự nhiên
hay không. Boxplot giúp quan sát trung vị, khoảng tứ phân vị và những điểm nằm xa phần lớn
dữ liệu.

Phân phối không phải là kết luận cuối cùng về số cụm. Nó chỉ giúp hình thành giả thuyết ban
đầu trước khi dùng thuật toán và chỉ số đánh giá.

- Vẽ histogram cho từng đặc trưng.
- Vẽ boxplot cho ba đặc trưng.
- So sánh hình dạng phân phối giữa các biến.

## 7. Phát hiện giá trị bất thường bằng IQR

Khoảng tứ phân vị IQR được tính bằng Q3 trừ Q1. Hai ngưỡng tham khảo được xác định bằng Q1
trừ 1,5 lần IQR và Q3 cộng 1,5 lần IQR.

Điểm nằm ngoài hai ngưỡng có thể được xem là bất thường về mặt thống kê. Tuy nhiên, bất
thường không đồng nghĩa với sai. Một khách hàng có thu nhập rất cao vẫn có thể là dữ liệu
hợp lệ.

Vì vậy bài này ghi nhận outlier để đánh giá ảnh hưởng của chúng, thay vì xóa tự động. Điều
này phù hợp với nguyên tắc không làm thay đổi dữ liệu thật nếu chưa có lý do nghiệp vụ.

- Tính Q1, Q3 và IQR.
- Đếm số quan sát ngoài ngưỡng.
- In danh sách số lượng bất thường theo từng biến.
- Không xóa tự động.

## 8. Trực quan hóa quan hệ giữa các biến

Scatter plot giữa thu nhập và điểm chi tiêu là biểu đồ quan trọng vì hai biến này thường tạo
ra các nhóm khách hàng dễ quan sát. Có thể mở rộng bằng cách xem tuổi kết hợp với điểm chi
tiêu.

Các điểm nằm gần nhau trong không gian đặc trưng có xu hướng có khoảng cách nhỏ hơn. Tuy
nhiên, khi có nhiều đặc trưng, việc quan sát trên một mặt phẳng chỉ là hình chiếu nên vẫn
cần thuật toán để đánh giá toàn bộ không gian.

- Vẽ thu nhập và điểm chi tiêu.
- Vẽ tuổi và điểm chi tiêu.
- Quan sát các vùng có mật độ điểm cao.
- Không kết luận số cụm chỉ từ một biểu đồ.

## 9. Kết luận bước khám phá

Sau bước khám phá, dữ liệu đã được hiểu về cấu trúc, chất lượng và phạm vi giá trị. Ba đặc
trưng số được xác định để đưa vào phân cụm là tuổi, thu nhập hằng năm và điểm chi tiêu.

Bước tiếp theo là chuẩn hóa ba đặc trưng để tránh việc một biến có độ lớn lớn hơn chi phối
khoảng cách Euclid trong K-Means.

- Dữ liệu đủ điều kiện chuyển sang chuẩn hóa sau khi kiểm tra.
- Ba đặc trưng chính đã được xác định.
- Các biểu đồ được lưu vào thư mục kết quả.
