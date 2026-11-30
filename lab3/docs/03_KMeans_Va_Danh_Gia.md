# 03 – K-MEANS VÀ ĐÁNH GIÁ

## 1. Mục tiêu của phân cụm K-Means

K-Means là thuật toán học không giám sát dùng để chia các điểm dữ liệu thành K nhóm dựa trên
mức độ gần nhau. Trong bài này, mỗi khách hàng được biểu diễn bởi ba đặc trưng số sau chuẩn
hóa.

K-Means tìm các tâm cụm sao cho tổng khoảng cách bình phương từ điểm dữ liệu đến tâm cụm của
nó được giảm xuống. Sau khi hội tụ, mỗi khách hàng nhận một nhãn cụm.

- Thử nhiều giá trị K.
- Huấn luyện K-Means cho từng K.
- Lưu tổng bình phương khoảng cách.
- Tính chỉ số Silhouette.
- So sánh kết quả để chọn K.

## 2. Quy trình hoạt động của K-Means

Đầu tiên thuật toán khởi tạo K tâm cụm. Tiếp theo mỗi điểm được gán vào tâm gần nhất. Sau đó
tâm của từng cụm được cập nhật bằng trung bình các điểm thuộc cụm đó.

Quá trình gán và cập nhật được lặp lại cho đến khi tâm cụm ổn định hoặc đạt giới hạn số vòng
lặp. Đây là cơ chế cơ bản làm nên tên gọi K-Means vì tâm cụm được tính bằng giá trị trung
bình.

- Khởi tạo tâm.
- Gán điểm vào tâm gần nhất.
- Cập nhật tâm bằng trung bình.
- Lặp đến khi hội tụ.

## 3. Vì sao phải thử nhiều K

Số cụm K không được biết trước. Nếu chọn K quá nhỏ, nhiều nhóm khách hàng khác nhau có thể
bị gộp chung. Nếu chọn K quá lớn, một nhóm tự nhiên có thể bị chia thành quá nhiều nhóm nhỏ.

Vì vậy thay vì chọn K theo cảm tính, chương trình thử một khoảng giá trị, ví dụ từ 2 đến 10,
rồi dùng các chỉ số đánh giá để hỗ trợ quyết định.

- Thử K từ 2 đến 10.
- Không mặc định K chỉ vì đây là giá trị quen thuộc.
- Kết hợp nhiều chỉ số và khả năng diễn giải.

## 4. Chỉ số tổng bình phương khoảng cách

Inertia là tổng bình phương khoảng cách từ mỗi điểm đến tâm cụm mà nó được gán. Khi K tăng,
inertia thường giảm vì có nhiều tâm hơn để đại diện dữ liệu.

Elbow được tìm bằng cách quan sát tốc độ giảm của inertia. Khi thêm cụm nhưng mức cải thiện
bắt đầu nhỏ đi, vị trí đó có thể là một lựa chọn hợp lý.

- Vẽ đường K theo inertia.
- Tìm vùng tốc độ giảm bắt đầu chậm lại.
- Không dùng elbow như tiêu chí duy nhất.

## 5. Chỉ số Silhouette

Silhouette đánh giá đồng thời mức độ gần một điểm với các điểm trong cùng cụm và mức độ tách
khỏi cụm gần nhất khác. Giá trị càng cao thường cho thấy cụm càng gọn và tách biệt.

Giá trị gần 1 là dấu hiệu tốt, giá trị quanh 0 cho thấy các cụm chồng lấn, còn giá trị âm có
thể cho thấy điểm được gán vào cụm chưa phù hợp.

- Tính Silhouette cho từng K.
- Vẽ biểu đồ K theo Silhouette.
- Ưu tiên cấu hình có điểm cao nếu vẫn có ý nghĩa thực tế.

## 6. Hai chỉ số bổ sung

Davies-Bouldin đánh giá mức tương đồng giữa mỗi cụm với cụm giống nó nhất. Giá trị thấp
thường tốt hơn. Calinski-Harabasz so sánh mức phân tán giữa các cụm với mức phân tán trong
cụm; giá trị cao thường tốt hơn.

Dùng nhiều chỉ số giúp tránh việc quyết định chỉ dựa vào một con số. Tuy nhiên các chỉ số
nội tại vẫn không thay thế được kiến thức nghiệp vụ.

- Tính Davies-Bouldin.
- Tính Calinski-Harabasz.
- Đối chiếu cả ba nhóm chỉ số.

## 7. Kết quả thử nghiệm trên dữ liệu

Với bộ dữ liệu hiện tại, sau khi chuẩn hóa ba đặc trưng, chương trình thử K từ 2 đến 10. Chỉ
số Silhouette cao nhất trong lần chạy có trạng thái ngẫu nhiên cố định là ở K = 6, khoảng
0,4274.

K = 5 cũng cho kết quả gần với K = 6 và có thể là một phương án dễ diễn giải. Vì vậy quyết
định cuối cùng nên xem đồng thời biểu đồ, chỉ số và mục tiêu phân khúc khách hàng.

- K = 6 có Silhouette khoảng 0,4274 trong lần chạy này.
- K = 5 cũng là ứng viên đáng xem xét.
- Giữ random_state cố định để kết quả tái lập.

## 8. Huấn luyện mô hình cuối

Sau khi lựa chọn K, chương trình huấn luyện một mô hình K-Means cuối với số cụm đã chọn. Mỗi
khách hàng nhận một nhãn cụm từ 0 đến K-1.

Nhãn số chỉ là mã kỹ thuật, không phải thứ hạng khách hàng. Cụm 3 không có nghĩa là tốt hơn
cụm 1. Ý nghĩa phải được xác định từ đặc điểm trung bình của từng cụm.

- Huấn luyện mô hình cuối.
- Tạo cột nhãn cụm.
- Đếm số khách hàng trong mỗi cụm.
- Không diễn giải nhãn số như thứ hạng.

## 9. Kết luận bước phân cụm

K-Means cung cấp một cách có hệ thống để chia khách hàng thành các nhóm có đặc điểm tương
đồng. Việc thử nhiều K và dùng chỉ số đánh giá giúp quyết định có cơ sở hơn.

Sau bước này cần phân tích centroid ở đơn vị gốc để đặt tên nhóm khách hàng, sau đó trực
quan hóa và rút ra kết luận nghiệp vụ.

- Có bảng so sánh K.
- Có mô hình K-Means cuối.
- Có nhãn cụm cho từng khách hàng.

### Ghi chú thực hành bổ sung 1

Nội dung này được giữ trong tài liệu để người thực hiện có thể đối chiếu từng bước,
hiểu lý do của thao tác và kiểm tra kết quả ngay trong Visual Studio Code.
Không nên bỏ qua bước kiểm tra vì kết quả phân cụm phụ thuộc trực tiếp vào chất lượng dữ liệu.
