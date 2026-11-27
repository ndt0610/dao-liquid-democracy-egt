# Bàn giao Giai đoạn 6 — Chốt khoa học

## Kiểm chứng và thời gian

- Chạy 6A: 401,73 giây; 6B: 129,52 giây; toàn lệnh 536,42 giây, 4 worker trên N=500, T=1000.
- 6A: 20 seed × 2 khởi đầu × 6 quy tắc = 240 chuỗi; 6B: 10 seed × 4 mức × 3 quy tắc = 120 chuỗi. Tổng 360. Tất cả kết quả mới ở `results/raw/phase6_*`, gồm 240 quỹ đạo nén của 6A và seed-window của cả hai thí nghiệm.
- `pytest`: **64/64 đạt**, 16,67 giây; log ở `../raw/pytest_phase6.log`. Hai hình mới có DPI xấp xỉ 300.
- 6B tại mức Snapshot tái hiện đúng tuyệt đối tỷ lệ thâu tóm và Nakamoto hậu kỳ của Baseline/Quadratic ở Giai đoạn 5 cho cùng 10 seed.

## Kết quả cơ chế (Bảng 05, Hình 08)

| Apathy high | Baseline | No delegation | Cap only | Depth only | Cap+depth |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vòng 0: VP tham gia | 0,8176 | 0,4564 | 0,8909 | 0,9507 | 0,8903 |
| 50 vòng đầu: VP kẹt | 0,1331 | 0,3417 | 0,0731 | 0,0352 | 0,0510 |
| 50 vòng đầu: D→C qua ứng viên sau | 0 | 0 | 0,0248 | 0,0364 | 0,0361 |
| Hậu kỳ: tỷ lệ thâu tóm | 0,9805 | 0,6000 | 0,9983 | 0,9825 | 0,9870 |

No-delegation giảm thâu tóm hậu kỳ rất rõ ở `healthy_start` (0,02475 so với 0,94775; $p_{Holm}=0,000321$). Ở `apathy_high`, chênh lệch -0,3805 **chưa qua Holm** ($p_{Holm}=0,1016$). Cap+depth có fallback sang C và ít phiếu kẹt hơn baseline trong 50 vòng đầu, nhưng chênh lệch thâu tóm sớm/hậu kỳ không có bằng chứng thống kê sau Holm. Không thể gán từng phiếu được cứu khỏi chu trình baseline vì lựa chọn ngẫu nhiên từng nút chưa được ghép phản thực. Các số chi tiết, SD, trung vị, IQR và từng phép thử ở [Bảng 05](../../results/tables/table05_mechanism_ablation.md).

## Độ nhạy bất bình đẳng (Bảng 06, Hình 09)

| Mức | Gini token đầu | Δ Nakamoto (Q−B) | Δ Gini (Q−B) | Δ thâu tóm (Q−B) | $p_{Holm}$ thâu tóm |
| --- | ---: | ---: | ---: | ---: | ---: |
| Pareto 2,00 | 0,312 | +21,24 | -0,0163 | -0,1995 | 1,0000 |
| Pareto 1,25 | 0,558 | +26,82 | +0,0339 | -0,7000 | 0,0625 |
| Pareto 0,80 | 0,850 | +48,18 | -0,2205 | -0,4830 | 0,03125 |
| VP Snapshot | 0,986 | +2,516 | -0,0572 | 0 | 1,0000 |

Điểm Pareto 0,80 cho thấy phân tán quyền lực và chống thâu tóm **cùng cải thiện**, còn điểm Snapshot cho thấy **tách rời**. Không có đường suy giảm đơn điệu hoặc ngưỡng liên tục được xác định. Độ lệch giữa $\hat\alpha=0,388$ của phần đuôi VP Snapshot và các alpha Pareto tổng hợp không phải phép so sánh cùng bộ sinh. [Bảng 06](../../results/tables/table06_decoupling_boundary.md) chứa p Holm cho đủ bốn chỉ số.

## Nhận định → Bằng chứng → Giới hạn

| Nhận định | Bằng chứng | Giới hạn |
| --- | --- | --- |
| Tắt ủy quyền làm giảm tham gia vòng đầu | Bảng 05, apathy 0,4564 so với 0,8176; $p_{Holm}=0,000050$ | Quy tắc D bỏ trắng và chịu agency loss là giả định của mô hình |
| No-delegation có hiệu ứng hậu kỳ phụ thuộc điều kiện đầu | Bảng 05, healthy $p_{Holm}=0,000321$; apathy $p_{Holm}=0,1016$ | Fermi làm thay đổi chiến lược, không chỉ khóa phiếu D |
| Cap/depth giảm kẹt và tạo fallback sang C | Bảng 05, apathy sớm stuck 0,0510 vs 0,1331; reroute-to-C 0,0361 | Không chứng minh fallback gây tăng capture; phép thử capture không qua Holm |
| VP phân tán tốt hơn không bảo đảm giảm capture ở mức Snapshot | Bảng 06, ba chỉ số $p_{Holm}=0,007812$, capture 1,000 ở cả hai quy tắc | Một đề xuất, 10 seed, mạng và nhãn tổng hợp; không nói Arbitrum bị thông đồng |

Đọc [REPORT.md](../../REPORT.md) để xem dẫn xuất, nghiên cứu liên quan, diễn giải đầy đủ và lệnh tái lập ở [README.md](../../README.md).
