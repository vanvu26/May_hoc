DỮ LIỆU VÀ TIỀN XỬ LÝ

Mục đích: tài liệu hóa nội dung theo đúng notebook và hỗ trợ thuyết trình.

01. Dữ liệu được đọc bằng pandas.read_csv.

02. Tên cột được chuẩn hóa bằng strip và lower để giảm lỗi do định dạng.

03. Target được xác định bằng chuỗi medv.

04. Tất cả cột khác được xem là feature.

05. Code kiểm tra các cột bắt buộc trước khi huấn luyện.

06. Dataset rỗng sẽ làm chương trình dừng với lỗi rõ ràng.

07. Giá trị thiếu cũng được kiểm tra trước khi train.

08. Các feature được chuyển sang kiểu số.

09. Target medv được chuyển sang kiểu số.

10. Sau khi kiểm tra, X và y được tách riêng.

11. X chứa 13 feature.

12. y chứa medv.

13. train_test_split được dùng để tạo hai tập có nhãn.

14. Test size 0.20 tương ứng 20 phần trăm dữ liệu.

15. Với 404 dòng, tập train có 323 dòng.

16. Tập test có 81 dòng.

17. random_state 42 làm cho split ổn định.

18. StandardScaler được fit trên X_train.

19. X_train sau đó được transform.

20. X_test chỉ transform bằng scaler đã học từ train.

21. Không fit scaler trên X_test.

22. Cách làm này tránh leakage thông tin từ test vào quá trình học.

23. MLP cần dữ liệu đầu vào có scale hợp lý để tối ưu ổn định hơn.

24. Target cũng được scale riêng cho MLP.

25. Target scaler chỉ fit trên y_train.

26. Prediction của MLP được inverse_transform trước khi tính metrics.

27. Nhờ vậy metrics được tính trên thang đo medv ban đầu.

28. Baseline cũng được train trên cùng X_train đã chuẩn hóa để quy trình preprocessing nhất quán.

29. File boston_test_data.csv được giữ riêng vì nó không có target.

30. File Kaggle test chỉ được dùng ở bước prediction cuối.

31. Scaler được lưu thành file để có thể dùng lại cho dữ liệu mới.

32. Đây là phần quan trọng để pipeline có tính tái sử dụng.

CÂU HỎI THƯỜNG GẶP KHI THUYẾT TRÌNH

Nhóm câu hỏi 1:
01. Bước này dùng để làm gì trong pipeline?

02. Input và output của bước này là gì?

03. Vì sao bước này được thực hiện trước bước tiếp theo?

04. Nếu bỏ bước này thì mô hình có thể gặp vấn đề gì?

05. Con số hoặc kết quả ở bước này được lưu ở file nào?

06. Kết quả này nên được giải thích bằng metric hay bằng biểu đồ?

07. Điểm nào trong code chứng minh rằng PyTorch đang được sử dụng?

08. Dữ liệu nào được dùng để train và dữ liệu nào được dùng để đánh giá?

09. Có nguy cơ data leakage ở bước này không và code xử lý thế nào?

10. Nếu giảng viên hỏi vì sao dùng 100 epoch thì trả lời theo yêu cầu thực hành và cấu hình cố định.

11. Nếu hỏi vì sao learning rate 0.001 thì nói đây là hyperparameter được chọn cho bài thực hành.

12. Nếu hỏi model nào tốt nhất thì không đoán; đọc trực tiếp metrics.csv.

13. Nếu hỏi vì sao không tính R2 cho Kaggle test thì trả lời vì file không có medv.

14. Nếu hỏi vì sao target phải inverse transform thì giải thích để metrics có cùng thang với target ban đầu.

15. Nếu hỏi vì sao test scaler không fit lại thì giải thích tránh leakage và giữ cùng phép biến đổi.

Nhóm câu hỏi 2:
01. Bước này dùng để làm gì trong pipeline?

02. Input và output của bước này là gì?

03. Vì sao bước này được thực hiện trước bước tiếp theo?

04. Nếu bỏ bước này thì mô hình có thể gặp vấn đề gì?

05. Con số hoặc kết quả ở bước này được lưu ở file nào?

06. Kết quả này nên được giải thích bằng metric hay bằng biểu đồ?

07. Điểm nào trong code chứng minh rằng PyTorch đang được sử dụng?

08. Dữ liệu nào được dùng để train và dữ liệu nào được dùng để đánh giá?

09. Có nguy cơ data leakage ở bước này không và code xử lý thế nào?

10. Nếu giảng viên hỏi vì sao dùng 100 epoch thì trả lời theo yêu cầu thực hành và cấu hình cố định.

11. Nếu hỏi vì sao learning rate 0.001 thì nói đây là hyperparameter được chọn cho bài thực hành.

12. Nếu hỏi model nào tốt nhất thì không đoán; đọc trực tiếp metrics.csv.

13. Nếu hỏi vì sao không tính R2 cho Kaggle test thì trả lời vì file không có medv.

14. Nếu hỏi vì sao target phải inverse transform thì giải thích để metrics có cùng thang với target ban đầu.

15. Nếu hỏi vì sao test scaler không fit lại thì giải thích tránh leakage và giữ cùng phép biến đổi.

Nhóm câu hỏi 3:
01. Bước này dùng để làm gì trong pipeline?

02. Input và output của bước này là gì?

03. Vì sao bước này được thực hiện trước bước tiếp theo?

04. Nếu bỏ bước này thì mô hình có thể gặp vấn đề gì?

05. Con số hoặc kết quả ở bước này được lưu ở file nào?

06. Kết quả này nên được giải thích bằng metric hay bằng biểu đồ?

07. Điểm nào trong code chứng minh rằng PyTorch đang được sử dụng?

08. Dữ liệu nào được dùng để train và dữ liệu nào được dùng để đánh giá?

09. Có nguy cơ data leakage ở bước này không và code xử lý thế nào?

10. Nếu giảng viên hỏi vì sao dùng 100 epoch thì trả lời theo yêu cầu thực hành và cấu hình cố định.

11. Nếu hỏi vì sao learning rate 0.001 thì nói đây là hyperparameter được chọn cho bài thực hành.

12. Nếu hỏi model nào tốt nhất thì không đoán; đọc trực tiếp metrics.csv.

13. Nếu hỏi vì sao không tính R2 cho Kaggle test thì trả lời vì file không có medv.

14. Nếu hỏi vì sao target phải inverse transform thì giải thích để metrics có cùng thang với target ban đầu.

15. Nếu hỏi vì sao test scaler không fit lại thì giải thích tránh leakage và giữ cùng phép biến đổi.

Nhóm câu hỏi 4:
01. Bước này dùng để làm gì trong pipeline?

02. Input và output của bước này là gì?

03. Vì sao bước này được thực hiện trước bước tiếp theo?

04. Nếu bỏ bước này thì mô hình có thể gặp vấn đề gì?

05. Con số hoặc kết quả ở bước này được lưu ở file nào?

06. Kết quả này nên được giải thích bằng metric hay bằng biểu đồ?

07. Điểm nào trong code chứng minh rằng PyTorch đang được sử dụng?

08. Dữ liệu nào được dùng để train và dữ liệu nào được dùng để đánh giá?

09. Có nguy cơ data leakage ở bước này không và code xử lý thế nào?

10. Nếu giảng viên hỏi vì sao dùng 100 epoch thì trả lời theo yêu cầu thực hành và cấu hình cố định.

11. Nếu hỏi vì sao learning rate 0.001 thì nói đây là hyperparameter được chọn cho bài thực hành.

12. Nếu hỏi model nào tốt nhất thì không đoán; đọc trực tiếp metrics.csv.

13. Nếu hỏi vì sao không tính R2 cho Kaggle test thì trả lời vì file không có medv.

14. Nếu hỏi vì sao target phải inverse transform thì giải thích để metrics có cùng thang với target ban đầu.

15. Nếu hỏi vì sao test scaler không fit lại thì giải thích tránh leakage và giữ cùng phép biến đổi.

KẾT LUẬN

Phần tài liệu này dùng để đọc cùng notebook, giúp người trình bày hiểu mục đích, dữ liệu, mô hình, đánh giá và cách kết luận.
