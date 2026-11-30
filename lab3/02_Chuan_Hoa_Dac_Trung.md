# 02 – CHUẨN HÓA ĐẶC TRƯNG

## 1. Mục tiêu của chuẩn hóa

K-Means dựa trên khoảng cách giữa điểm dữ liệu và tâm cụm. Vì vậy nếu các biến có thang đo
khác nhau, biến có độ lớn lớn có thể đóng góp nhiều hơn vào khoảng cách.

Chuẩn hóa giúp đưa các đặc trưng về thang đo tương đối đồng đều. Nhờ đó thuật toán đánh giá
mức độ giống nhau dựa trên toàn bộ đặc trưng thay vì thiên về một biến chỉ vì đơn vị đo lớn
hơn.

- Chuẩn bị ma trận đặc trưng số.
- Dùng StandardScaler.
- Kiểm tra trung bình và độ lệch chuẩn sau chuẩn hóa.
- Giữ lại dữ liệu gốc để diễn giải kết quả.

## 2. Vì sao không đưa mã khách hàng vào

Mã khách hàng chỉ là định danh. Ví dụ khách hàng 1 và khách hàng 2 không có nghĩa là họ
giống nhau hơn khách hàng 1 và khách hàng 150.

Nếu đưa mã vào khoảng cách, thuật toán có thể coi chênh lệch mã là một đặc trưng có ý nghĩa,
dẫn đến phân cụm sai về mặt nghiệp vụ.

- Loại CustomerID khỏi ma trận phân cụm.
- Không chuẩn hóa mã định danh rồi đưa vào mô hình.

## 3. Vì sao không dùng trực tiếp Genre trong mô hình chính

Genre là biến phân loại, trong khi bài thực hành yêu cầu chuẩn hóa Age, Annual Income và
Spending Score. Việc mã hóa giới tính thành 0 và 1 có thể tạo ra quan hệ khoảng cách số
không phản ánh đúng ý nghĩa của biến phân loại.

Để bám sát yêu cầu bài, mô hình chính sử dụng ba biến số. Genre vẫn có thể được giữ lại để
mô tả kết quả hoặc thực hiện phân tích phụ nếu giảng viên yêu cầu.

- Mô hình chính dùng ba biến số.
- Genre được giữ trong bảng gốc để tham khảo.

## 4. Công thức chuẩn hóa

Với mỗi đặc trưng, StandardScaler biến đổi giá trị x thành giá trị z bằng cách lấy x trừ
trung bình rồi chia cho độ lệch chuẩn.

Giá trị sau chuẩn hóa cho biết một quan sát nằm cao hay thấp bao nhiêu độ lệch chuẩn so với
trung bình của đặc trưng đó. Vì vậy các biến có đơn vị ban đầu khác nhau trở nên dễ so sánh
trong tính khoảng cách.

- Công thức: z = (x - trung bình) / độ lệch chuẩn.
- Giá trị trung bình sau chuẩn hóa xấp xỉ 0.
- Độ lệch chuẩn sau chuẩn hóa xấp xỉ 1.

## 5. Thực hiện bằng thư viện học máy

Trong chương trình, StandardScaler được tạo và huấn luyện trên ba đặc trưng. Sau đó dữ liệu
được biến đổi thành ma trận đã chuẩn hóa.

Việc tách dữ liệu gốc và dữ liệu chuẩn hóa giúp phần phân tích sau cùng có thể quay về đơn
vị tuổi, nghìn đô la và điểm chi tiêu thay vì chỉ nhìn các giá trị chuẩn hóa.

- Tạo đối tượng StandardScaler.
- Thực hiện fit_transform trên ba biến.
- Lưu kết quả vào ma trận riêng.
- Kiểm tra vài dòng trước và sau chuẩn hóa.

## 6. Kiểm tra sau chuẩn hóa

Sau khi chuẩn hóa, cần kiểm tra lại trung bình và độ lệch chuẩn. Đây là bước xác nhận rằng
phép biến đổi đã thực hiện đúng.

Nếu kết quả không gần 0 và 1, cần xem lại cách tính hoặc dữ liệu đầu vào. Không nên tiếp tục
K-Means khi bước tiền xử lý chưa được xác nhận.

- Tính trung bình từng cột.
- Tính độ lệch chuẩn từng cột.
- Hiển thị bảng kiểm tra.

## 7. Tác động đến K-Means

K-Means thường dùng khoảng cách Euclid để xác định điểm nào gần tâm cụm hơn. Khi chưa chuẩn
hóa, chênh lệch thu nhập có thể lớn hơn nhiều so với chênh lệch tuổi hoặc điểm chi tiêu.

Sau chuẩn hóa, cả ba đặc trưng có cơ hội đóng góp cân bằng hơn. Điều này không đảm bảo cụm
sẽ hoàn hảo, nhưng giúp quá trình phân cụm phù hợp hơn với mục tiêu so sánh nhiều đặc trưng.

- So sánh phạm vi dữ liệu trước và sau.
- Giải thích vai trò của khoảng cách.
- Dùng dữ liệu chuẩn hóa cho K-Means.

## 8. Không thay đổi dữ liệu gốc

Chuẩn hóa là phép biến đổi phục vụ mô hình, không phải xóa hoặc sửa dữ liệu gốc. Bảng ban
đầu vẫn được giữ để diễn giải tâm cụm sau này.

Khi phân tích centroid, có thể chuyển tâm cụm từ không gian chuẩn hóa về đơn vị ban đầu bằng
phép biến đổi ngược của scaler.

- Giữ dataframe gốc.
- Giữ scaler đã huấn luyện.
- Dùng inverse_transform khi cần diễn giải centroid.

## 9. Kết luận bước chuẩn hóa

Sau bước này, dữ liệu đã có ma trận đặc trưng số cùng thang đo tương đối đồng đều. Đây là
đầu vào phù hợp để thử nhiều giá trị số cụm.

Bước kế tiếp là chạy K-Means với nhiều giá trị K, theo dõi độ giảm của tổng bình phương
khoảng cách và chỉ số Silhouette để chọn cấu hình hợp lý.

- Dữ liệu chuẩn hóa đã sẵn sàng.
- Không đưa mã định danh vào mô hình.
- Giữ dữ liệu gốc cho bước diễn giải.

### Ghi chú thực hành bổ sung 1

Nội dung này được giữ trong tài liệu để người thực hiện có thể đối chiếu từng bước,
hiểu lý do của thao tác và kiểm tra kết quả ngay trong Visual Studio Code.
Không nên bỏ qua bước kiểm tra vì kết quả phân cụm phụ thuộc trực tiếp vào chất lượng dữ liệu.

### Ghi chú thực hành bổ sung 2

Nội dung này được giữ trong tài liệu để người thực hiện có thể đối chiếu từng bước,
hiểu lý do của thao tác và kiểm tra kết quả ngay trong Visual Studio Code.
Không nên bỏ qua bước kiểm tra vì kết quả phân cụm phụ thuộc trực tiếp vào chất lượng dữ liệu.
