XÂY DỰNG MLP BẰNG PYTORCH

Mục đích: tài liệu hóa nội dung theo đúng notebook và hỗ trợ thuyết trình.

01. MLP là mạng neural nhiều lớp phù hợp với bài toán hồi quy.

02. Model kế thừa từ torch.nn.Module.

03. Input của model có kích thước bằng số feature.

04. Dataset có 13 feature nên input size là 13.

05. Hidden layer đầu tiên có 32 neuron.

06. ReLU được đặt sau hidden layer đầu tiên.

07. Hidden layer thứ hai có 16 neuron.

08. ReLU tiếp tục được sử dụng ở hidden layer thứ hai.

09. Output layer có 1 neuron.

10. Một neuron output phù hợp với dự đoán một giá trị medv.

11. Không dùng softmax vì đây không phải bài toán phân loại.

12. Không dùng sigmoid vì target là giá trị liên tục.

13. Architecture được viết bằng nn.Sequential.

14. forward truyền tensor qua network và trả về output.

15. Loss function là nn.MSELoss.

16. MSE phù hợp với mục tiêu tối thiểu hóa sai số bình phương.

17. Optimizer là torch.optim.Adam.

18. Learning rate được đặt là 0.001.

19. Adam cập nhật trọng số dựa trên gradient.

20. Trước mỗi bước cập nhật, gradient cũ được xóa bằng zero_grad.

21. Forward pass tạo prediction.

22. Loss được tính giữa prediction và target scaled.

23. loss.backward thực hiện backpropagation.

24. optimizer.step cập nhật các tham số.

25. Mô hình được train 100 epoch.

26. Dataset nhỏ nên code sử dụng full-batch training cho đơn giản và dễ trình bày.

27. Biến BATCH_SIZE được ghi lại như một hyperparameter tài liệu hóa.

28. Train loss được lưu sau mỗi epoch.

29. Test loss cũng được theo dõi để quan sát xu hướng.

30. Không nên gọi test loss là validation loss trong cách đánh giá hiện tại.

31. Cuối training model được chuyển sang eval mode.

32. torch.no_grad được dùng khi suy luận.

33. State của MLP được lưu vào mlp_regressor.pth.

34. File pth cũng lưu metadata về feature và target.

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
