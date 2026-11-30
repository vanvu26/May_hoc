SO SÁNH MÔ HÌNH

Mục đích: tài liệu hóa nội dung theo đúng notebook và hỗ trợ thuyết trình.

01. Bài yêu cầu so sánh MLP với ba mô hình hồi quy.

02. Linear Regression là baseline tuyến tính.

03. Linear Regression dễ hiểu và dùng làm mốc cơ bản.

04. Decision Tree Regression học quy tắc chia dữ liệu theo feature.

05. Decision Tree có khả năng biểu diễn quan hệ phi tuyến.

06. Một cây đơn có thể nhạy với dữ liệu và dễ tổng quát kém.

07. Random Forest kết hợp nhiều cây quyết định.

08. Ensemble giúp giảm sự phụ thuộc vào một cây đơn.

09. Ba baseline được train trên cùng tập train.

10. Ba baseline được đánh giá trên cùng tập test.

11. Điều này làm cho so sánh giữa model công bằng hơn.

12. Các baseline được xây bằng scikit-learn.

13. LinearRegression không cần network training loop.

14. DecisionTreeRegressor cũng không dùng gradient descent.

15. RandomForestRegressor dùng nhiều cây với random_state cố định.

16. MLP dùng gradient descent thông qua Adam.

17. MSE là metric chính để xem sai số bình phương.

18. MAE bổ sung góc nhìn dễ hiểu về độ lệch tuyệt đối.

19. R2 càng cao thường càng tốt trong cùng bài toán.

20. MSE và MAE càng thấp thường càng tốt.

21. Không được kết luận model tốt nhất trước khi xem output thực tế.

22. metrics.csv cung cấp bảng số liệu để xếp hạng.

23. Nếu Random Forest có MSE thấp nhất thì nó là model tốt nhất theo MSE.

24. Nếu MLP không đứng đầu vẫn hoàn thành yêu cầu so sánh.

25. Mục tiêu của bài là đánh giá thực nghiệm.

26. MLP có thể học phi tuyến nhưng kết quả phụ thuộc kiến trúc và hyperparameter.

27. Random Forest thường mạnh trên dữ liệu dạng bảng.

28. Linear Regression có lợi thế về sự đơn giản và khả năng giải thích.

29. Decision Tree dễ minh họa cách chia nhưng có thể kém ổn định.

30. Không nên so sánh bằng một vài mẫu prediction riêng lẻ.

31. Nên nhìn cả bảng metrics và biểu đồ.

32. Model artifacts được lưu để có thể kiểm tra hoặc tái sử dụng.

33. joblib được dùng cho model sklearn.

34. torch.save được dùng cho MLP.

35. Scaler cũng được lưu vì preprocessing là một phần của pipeline.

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

KẾT LUẬN

Phần tài liệu này dùng để đọc cùng notebook, giúp người trình bày hiểu mục đích, dữ liệu, mô hình, đánh giá và cách kết luận.
