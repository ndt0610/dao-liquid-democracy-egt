# Giai đoạn 5.2 — Biểu đồ tương tác và giải thích mô hình

Ứng dụng Streamlit giữ bốn tab tải lười. Plotly phục vụ biểu đồ tương tác trên web; `src/dao_egt/` vẫn là lõi toán và mô phỏng. Bảy PNG báo cáo 300 DPI cùng toàn bộ CSV mô phỏng cũ được giữ nguyên.

## Những thay đổi có thể thử ngay

1. Mở **ODE và tam giác**: rê chuột trên điểm cân bằng để xem A/D/C, LASE, ESS số và sai số dư; kéo vùng để phóng to; chọn `Tỷ lệ A ban đầu` và `Tỷ lệ C ban đầu`, rồi bấm tính. D được tính bằng `1 − A − C`. Hộp chẩn đoán phân biệt điểm hút cục bộ với kết luận toàn cục.
2. Mở **Mạng ủy quyền**: rê chuột xem tuyến, quyền phiếu và trạng thái từng ví; chọn nút trực tiếp hoặc dùng ba nút chọn nhanh. Câu kết luận vòng tính từ kết quả bỏ phiếu thật của mô hình; Nakamoto bằng 1 được giải thích là một đại biểu giữ hơn nửa quyền phiếu hữu hiệu.
3. Mở **Mô phỏng sống**: chạy ba quy tắc từ cùng trạng thái đầu, sau đó bấm chú giải để ẩn/hiện quy tắc và kéo thanh `Soi trạng thái tại vòng t`. Thanh này chỉ đọc `session_state` và không chạy lại mô phỏng. Thời gian chạy, seed, N và T được ghi ngay trên kết quả.
4. Mở **Kết quả nghiên cứu**: chọn trạng thái đầu và chỉ số của biểu đồ ghép cặp từng seed; rê chuột xem giá trị. Bảng gốc cho chọn cột để tránh một bảng quá rộng. Bảy PNG gốc vẫn có thể tải về.

## Ranh giới khoa học

- Phe C thắng khi **đã đủ túc số** và phiếu C vượt 50% phiếu A+C được kiểm trong vòng đó; đó không phải ngưỡng 50% mọi ví.
- Phân loại ODE dựa trên các điểm hút cục bộ tìm bằng số và quỹ đạo tự chọn hữu hạn thời gian. Nó không chứng minh mọi điều kiện đầu đi về một kết cục.
- `alpha_hat` của VP quan sát là ước lượng đuôi trên của 832 cử tri đã bỏ phiếu; `alpha=1.25` là tham số phân phối giả lập. Hai giá trị có thiết kế lấy mẫu khác nhau nên không thể một mình giải thích chênh lệch kết quả.
- Trong bảng Snapshot, căn bậc hai cải thiện Nakamoto, Gini toàn mạng và entropy chuẩn hóa trong 10 seed so với quy tắc cơ bản (`p Holm ≈ 0,0098`), nhưng chưa thấy giảm thâu tóm hậu kỳ (`p Holm = 1`).

## Kiểm tra

```powershell
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\streamlit.exe run app.py --server.address 127.0.0.1
```

`tests/test_app.py` kiểm tra biểu đồ Plotly ở tab ODE, mạng và nghiên cứu, điểm đầu tùy chọn, điểm đầu không hợp lệ và thanh tua vòng không tính lại mô phỏng. Toàn bộ bộ kiểm thử: **60 đạt**; `pip check` không có xung đột. AppTest bổ sung ở N=80 cho mạng và N=500, T=100 cho mô phỏng đều render không có exception. Trình duyệt nội bộ không kết nối được trong lượt hoàn thiện này; thao tác click/zoom trong trình duyệt vẫn cần xem lại khi kết nối UI hoạt động.
