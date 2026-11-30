HUẤN LUYỆN VÀ ĐÁNH GIÁ

Mục đích: tài liệu hóa nội dung theo đúng notebook và hỗ trợ thuyết trình.

01. Dữ liệu chuẩn hóa được chuyển từ numpy array sang torch tensor.

02. Tensor dùng float32 để phù hợp với PyTorch.

03. Target được reshape thành vector cột.

04. Mỗi epoch bắt đầu bằng model.train.

05. optimizer.zero_grad được gọi trước forward pass.

06. Prediction được tạo từ toàn bộ training tensor.

07. Loss train được tính bằng MSELoss.

08. Backward pass tạo gradient cho các tham số.

09. Adam cập nhật trọng số.

10. Sau update, model.eval được dùng cho đánh giá tạm thời.

11. torch.no_grad giúp không xây dựng graph gradient trong evaluation.

12. Test loss được lưu theo từng epoch.

13. Sau 100 epoch, model tạo prediction cho test set.

14. Prediction đang ở thang target đã chuẩn hóa.

15. Target scaler được dùng inverse_transform để đưa prediction về thang medv.

16. MSE được tính giữa y_test và prediction gốc.

17. MAE được tính để biểu diễn sai số tuyệt đối trung bình.

18. R2 được tính để đo mức độ phù hợp với biến thiên target.

19. Kết quả MLP được đưa vào bảng kết quả chung.

20. metrics.csv là file tổng hợp kết quả các model.

21. predictions.csv lưu prediction của từng model trên cùng test set.

22. Training curve giúp quan sát quá trình giảm loss.

23. Trục ngang của training curve là epoch.

24. Trục dọc là MSE của target đã scale.

25. Actual versus predicted là scatter plot giữa giá trị thật và giá trị dự đoán.

26. Đường chéo thể hiện trường hợp prediction bằng actual.

27. Điểm càng gần đường chéo thường càng tốt.

28. Các điểm xa đường chéo là các trường hợp sai số lớn.

29. Biểu đồ không thay thế cho metrics.

30. Metrics và biểu đồ phải được đọc cùng nhau.

31. Khi thuyết trình cần phân biệt loss scaled với MSE trên thang medv.

32. Điều này tránh nhầm con số trong notebook với con số báo cáo.

33. Kết quả được lưu ra file để kiểm tra sau khi notebook kết thúc.

34. Cách lưu artifact giúp bài có tính tái lập.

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
