# 04 – PHÂN TÍCH KẾT QUẢ VÀ KẾT LUẬN

## 1. Mục tiêu của phân tích kết quả

Phân cụm chỉ có giá trị khi chúng ta hiểu được các nhóm được tạo ra. Vì nhãn cụm không có
tên sẵn, cần xem đặc điểm trung bình của từng nhóm rồi diễn giải thành các phân khúc khách
hàng.

Phân tích cuối cùng phải quay về đơn vị ban đầu để người đọc dễ hiểu. Ví dụ, nói khách hàng
có thu nhập trung bình khoảng bao nhiêu nghìn đô la và điểm chi tiêu khoảng bao nhiêu sẽ rõ
ràng hơn việc chỉ nói giá trị chuẩn hóa.

- Tính trung bình từng đặc trưng theo cụm.
- Đưa centroid về đơn vị gốc.
- Đếm quy mô từng cụm.
- Đặt tên mô tả cho nhóm.

## 2. Đọc bảng đặc trưng của từng cụm

Bảng tổng hợp theo cụm cho biết tuổi trung bình, thu nhập trung bình và điểm chi tiêu trung
bình. Khi so sánh ba cột này, chúng ta có thể nhận ra các nhóm có hành vi khác nhau.

Một nhóm có thu nhập cao và điểm chi tiêu cao có thể được mô tả là nhóm khách hàng giá trị
cao. Một nhóm có thu nhập cao nhưng điểm chi tiêu thấp có thể là nhóm cần chiến lược kích
thích chi tiêu.

- So sánh tuổi.
- So sánh thu nhập.
- So sánh điểm chi tiêu.
- Không dựa vào một biến duy nhất.

## 3. Diễn giải các nhóm khách hàng

Việc đặt tên cụm cần dựa trên dữ liệu chứ không dựa trên cảm giác. Có thể sử dụng các nhãn
mô tả như khách hàng chi tiêu cao, khách hàng chi tiêu thấp, nhóm thu nhập cao hoặc nhóm
trung bình.

Tên cụm chỉ nhằm hỗ trợ giao tiếp. Nhãn số của K-Means không có ý nghĩa cố định giữa các lần
chạy hoặc giữa các bộ dữ liệu khác nhau.

- Tên nhóm phải dựa trên centroid.
- Không coi số thứ tự cụm là thứ hạng.
- Giải thích bằng đặc điểm định lượng.

## 4. Phân tích quy mô cụm

Bên cạnh đặc điểm trung bình, số lượng khách hàng trong từng cụm cũng quan trọng. Một cụm
rất nhỏ có thể đại diện cho một phân khúc đặc biệt, trong khi cụm lớn có thể là nhóm khách
hàng phổ biến.

Quy mô cụm cũng giúp kiểm tra kết quả có bị lệch quá mạnh hay không. Một số trường hợp K quá
lớn tạo ra nhiều cụm rất nhỏ, làm giảm khả năng sử dụng trong thực tế.

- Đếm số khách hàng mỗi cụm.
- Tính tỷ lệ phần trăm.
- Kiểm tra cụm quá nhỏ.

## 5. Trực quan hóa kết quả

Biểu đồ phân tán giữa thu nhập và điểm chi tiêu giúp quan sát các cụm theo hai biến dễ diễn
giải. Màu sắc hoặc ký hiệu khác nhau cho từng cụm giúp nhìn nhanh vùng phân bố.

Vì mô hình dùng ba đặc trưng, biểu đồ hai chiều chỉ thể hiện một phần thông tin. Do đó kết
luận cuối cùng vẫn phải dựa trên bảng centroid của cả ba đặc trưng.

- Vẽ scatter plot theo cụm.
- Đánh dấu tâm cụm.
- Giữ bảng số liệu đi kèm biểu đồ.

## 6. Kiểm tra chất lượng bằng Silhouette

Chỉ số Silhouette được dùng để đánh giá mức độ gọn và tách biệt của các cụm. Trong bài này,
chỉ số được tính trên ma trận đã chuẩn hóa để phù hợp với không gian mà K-Means sử dụng.

Kết quả Silhouette không phải là tỷ lệ chính xác giống bài toán phân loại. Đây là chỉ số nội
tại phản ánh cấu trúc hình học của dữ liệu.

- Silhouette càng cao thường càng tốt.
- Không gọi Silhouette là độ chính xác.
- Kết hợp với biểu đồ và centroid.

## 7. Hạn chế của kết quả

K-Means phù hợp khi các nhóm có hình dạng tương đối gọn và việc dùng tâm trung bình có ý
nghĩa. Thuật toán có thể nhạy với outlier và giá trị K.

Kết quả còn phụ thuộc vào cách chọn đặc trưng, cách chuẩn hóa và khởi tạo. Vì vậy không nên
nói một cách tuyệt đối rằng các cụm là sự thật duy nhất về khách hàng.

- Nhạy với giá trị bất thường.
- Phụ thuộc vào K.
- Phụ thuộc vào đặc trưng được chọn.
- Có thể thử thuật toán khác nếu yêu cầu mở rộng.

## 8. Ý nghĩa thực tế của phân khúc

Phân khúc khách hàng có thể hỗ trợ cửa hàng xây dựng chiến lược tiếp thị khác nhau. Nhóm chi
tiêu cao có thể được ưu tiên chương trình chăm sóc, còn nhóm thu nhập cao nhưng chi tiêu
thấp có thể cần ưu đãi hoặc tìm hiểu nguyên nhân.

Đây là diễn giải mang tính hỗ trợ ra quyết định. Dữ liệu chỉ gồm một số thuộc tính cơ bản
nên không đủ để kết luận toàn bộ hành vi mua hàng của một người.

- Đề xuất chiến lược theo nhóm.
- Không suy diễn quá mức dữ liệu.
- Xem phân cụm là công cụ hỗ trợ.

## 9. Nội dung cần trình bày khi thuyết trình

Khi trình bày trực tiếp trên Visual Studio Code, có thể đi theo đúng thứ tự notebook: giới
thiệu dữ liệu, kiểm tra chất lượng, chuẩn hóa, thử K, đánh giá, chạy mô hình cuối và đọc
bảng kết quả.

Người thuyết trình nên giải thích được vì sao không dùng CustomerID, vì sao phải chuẩn hóa,
vì sao thử nhiều K và vì sao Silhouette được dùng để hỗ trợ chọn K.

- Nói rõ mục tiêu bài toán.
- Chỉ vào kết quả thực tế trong notebook.
- Giải thích lý do của từng bước.
- Kết luận bằng ý nghĩa của các nhóm.

## 10. Kết luận chung

Bài thực hành hoàn thành quy trình phân cụm khách hàng từ dữ liệu thô đến kết quả có thể
diễn giải. Quy trình gồm khám phá dữ liệu, chuẩn hóa, K-Means, đánh giá và phân tích phân
khúc.

Điểm quan trọng không chỉ là chạy được mô hình mà còn phải chứng minh lựa chọn được thực
hiện có lý do và có thể giải thích kết quả bằng số liệu.

- Có quy trình rõ ràng.
- Có kết quả định lượng.
- Có biểu đồ minh họa.
- Có giải thích ý nghĩa thực tế.
