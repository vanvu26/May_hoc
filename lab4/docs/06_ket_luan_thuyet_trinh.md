KẾT LUẬN VÀ THUYẾT TRÌNH

Mục đích: tài liệu hóa nội dung theo đúng notebook và hỗ trợ thuyết trình.

01. Mở đầu bằng việc nêu bài toán dự đoán giá nhà.

02. Giới thiệu dataset chính và số lượng dòng cột.

03. Nói rõ 13 feature và target medv.

04. Giải thích tại sao file Kaggle test không dùng để tính metrics.

05. Nêu cách chia 80/20 cho dữ liệu có nhãn.

06. Giải thích StandardScaler và tránh data leakage.

07. Sau đó giới thiệu MLP PyTorch.

08. Nói kiến trúc theo thứ tự 13-32-16-1.

09. Giải thích ReLU ở hai hidden layer.

10. Giải thích MSELoss cho hồi quy.

11. Giải thích Adam và learning rate 0.001.

12. Nói model được train 100 epoch.

13. Giải thích target được scale riêng cho MLP.

14. Nói prediction được inverse về thang medv trước metrics.

15. Tiếp theo giới thiệu ba baseline.

16. Linear Regression là baseline tuyến tính.

17. Decision Tree là mô hình cây phi tuyến.

18. Random Forest là ensemble nhiều cây.

19. Cho xem metrics.csv để so sánh MSE, MAE và R2.

20. Không tự bịa số nếu output đã có số thực tế.

21. Cho xem training curve để nói về quá trình học.

22. Cho xem actual versus predicted để giải thích độ lệch.

23. Nói rõ output của Kaggle test chỉ là prediction.

24. Không gọi prediction của file không nhãn là accuracy hay R2.

25. Các model được lưu trong thư mục models.

26. Các bảng và hình được lưu trong output.

27. Notebook được chia thành các cell nhỏ có markdown giải thích.

28. Mỗi cell nên trả lời một câu hỏi: đang làm gì và tại sao.

29. Khi giảng viên hỏi về scaler, nhấn mạnh chỉ fit trên train.

30. Khi hỏi về PyTorch, chỉ vào nn.Module và training loop.

31. Khi hỏi về MSE, giải thích sai số bình phương trung bình.

32. Khi hỏi về R2, nói đây là chỉ số về mức độ giải thích biến thiên.

33. Khi hỏi model tốt nhất, mở bảng kết quả và dựa trên metric.

34. Khi hỏi tại sao không dùng Kaggle test để đánh giá, nhắc rằng nó thiếu medv.

35. Kết thúc bằng việc nhấn mạnh pipeline có thể tái lập.

36. Project gồm data, src, notebook, models, output và docs.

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
