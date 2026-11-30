TỔNG QUAN BÀI TOÁN

Mục đích: tài liệu hóa nội dung theo đúng notebook và hỗ trợ thuyết trình.

01. Bài thực hành thuộc nhóm bài toán hồi quy với mục tiêu dự đoán giá trị liên tục.

02. Đề bài gốc yêu cầu xây dựng một Multilayer Perceptron để dự đoán giá nhà.

03. Bản triển khai này thay TensorFlow/Keras bằng PyTorch theo yêu cầu của bài.

04. Dataset chính được sử dụng là boston_data.csv từ bộ dữ liệu Kaggle đã cung cấp.

05. Dữ liệu chính có 404 dòng và 14 cột.

06. Có 13 biến đầu vào và một biến mục tiêu tên medv.

07. medv là giá trị cần dự đoán trong bài toán hồi quy.

08. File boston_test_data.csv có 102 dòng và chỉ chứa các biến đầu vào.

09. File test Kaggle không có medv nên không thể tính MSE hoặc R2 trên file đó.

10. Để đánh giá mô hình, boston_data.csv được chia thành train và test.

11. Tỷ lệ test được đặt là 20 phần trăm.

12. random_state được đặt bằng 42 để việc chia dữ liệu có thể tái lập.

13. Bài không chỉ đánh giá MLP mà còn yêu cầu so sánh với các mô hình hồi quy khác.

14. Ba mô hình đối chiếu là Linear Regression, Decision Tree Regression và Random Forest Regression.

15. Linear Regression cung cấp một baseline tuyến tính đơn giản.

16. Decision Tree cho phép mô hình hóa quan hệ phi tuyến bằng các phép chia nút.

17. Random Forest là ensemble gồm nhiều cây quyết định.

18. MLP được huấn luyện bằng loss MSE và optimizer Adam.

19. Metrics được sử dụng gồm MSE, MAE và R2.

20. MSE phạt mạnh các sai số lớn do sai số được bình phương.

21. MAE là sai số tuyệt đối trung bình và dễ diễn giải hơn.

22. R2 mô tả mức độ giải thích biến thiên của biến mục tiêu.

23. Ngoài bảng metrics, project tạo training curve cho MLP.

24. Project cũng tạo biểu đồ actual versus predicted để quan sát chất lượng dự đoán.

25. Mục tiêu của project là tạo một pipeline có thể chạy lại và giải thích được khi thuyết trình.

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
