# Giai đoạn 4 — Báo cáo bàn giao để nghiệm thu

## Đầu ra và kiểm thử

- Toàn bộ 46/46 bài kiểm thử đạt (`../raw/pytest_phase4.log`).
- Đã xuất `table01_main_summary`, `table02_paired_tests`, `table03_early_mechanism` ở cả CSV và Markdown trong thư mục này.
- Đã xuất đủ bảy hình `fig01`–`fig07` trong `../figures/`, mỗi hình có metadata xấp xỉ 300 DPI.
- Giai đoạn 4 chỉ đọc CSV đã lưu; không chạy lại 150 lượt mô phỏng và không cài thêm gói trực tiếp nào.

## Tóm tắt kết quả chính

Các số dưới đây là **trung bình giữa các seed**. `Tail` là vòng 800–999. Chi tiết Mean ± SD và Median [Q25–Q75] cho đủ 11 chỉ số ở `table01_main_summary.md`.

| N | Khởi đầu | Kịch bản | Thâu tóm toàn chuỗi | Thâu tóm Tail | x_A Tail | Stuck Tail | Gini all Tail | Nakamoto Tail | Entropy chuẩn hóa Tail |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 500 | healthy | Baseline | 0.6262 | 0.9477 | 0.0388 | 0.0175 | 0.6145 | 37.21 | 0.8168 |
| 500 | healthy | Cap + Depth | 0.7485 | 0.9985 | 0.0260 | 0.0043 | 0.5988 | 39.08 | 0.8265 |
| 500 | healthy | Quadratic | 0.2631 | 0.4930 | 0.1885 | 0.0941 | 0.5284 | 91.08 | 0.8793 |
| 500 | apathy high | Baseline | 0.9536 | 0.9805 | 0.0287 | 0.0028 | 0.6000 | 38.90 | 0.8254 |
| 500 | apathy high | Cap + Depth | 0.9291 | 1.0000 | 0.0261 | 0.0024 | 0.5996 | 38.89 | 0.8258 |
| 500 | apathy high | Quadratic | 0.7591 | 0.8300 | 0.0774 | 0.0365 | 0.3619 | 130.93 | 0.9384 |
| 1000 | apathy high | Baseline | 0.7730 | 0.8005 | 0.0869 | 0.0448 | 0.6632 | 61.23 | 0.8070 |
| 1000 | apathy high | Cap + Depth | 0.9865 | 1.0000 | 0.0256 | 0.0029 | 0.6110 | 71.53 | 0.8345 |
| 1000 | apathy high | Quadratic | 0.4374 | 0.5000 | 0.1767 | 0.0852 | 0.5200 | 183.92 | 0.8956 |

Tỷ lệ mất túc số bằng **0 ở cả chín nhóm**. Quadratic ở nhóm healthy, N=500 phân cực: 9/20 seed có thâu tóm Tail bằng 0, 8/20 bằng 1, ba seed còn lại nằm giữa.

## Kiểm định ghép cặp

`table02_paired_tests.md` chứa đủ 45 kiểm định Wilcoxon hai phía. Hiệu chỉnh Holm áp dụng cho **năm chỉ số trong từng nhóm** `(thí nghiệm, khởi đầu, cặp kịch bản)`. So sánh dùng cùng seed và loại cặp NaN; nếu mọi hiệu số bằng 0 thì p=1.

- Healthy, N=500: Quadratic so với Baseline giảm `tail_capture_rate` trung bình 0.4548; p=0.001465, **p Holm=0.005859**. `x_A` Tail và Nakamoto Tail cũng khác biệt sau hiệu chỉnh (p Holm lần lượt 0.000067 và 0.009459).
- Healthy, N=500: Quadratic so với Cap + Depth có p Holm=0.003662 cho thâu tóm Tail.
- Apathy high, N=500: thâu tóm Tail của Quadratic so với Baseline thấp hơn trung bình 0.1505 nhưng p Holm=0.2108; chưa đủ bằng chứng theo ngưỡng 0.05. Nakamoto, Gini all và Entropy chuẩn hóa cho thấy khác biệt sau hiệu chỉnh.
- Apathy high, N=1000: thâu tóm Tail của Quadratic so với Baseline thấp hơn trung bình 0.3005 nhưng p Holm=0.3164 với 10 cặp seed.
- Cap + Depth có tỷ lệ thâu tóm Tail cao hơn Baseline theo mô tả trong cả ba nhóm; **kiểm định ghép cặp không xác nhận khác biệt này ở ngưỡng 0.05**.

## Chẩn đoán 50 vòng đầu

`table03_early_mechanism.md` chứa trung bình/trung vị theo seed của sáu chỉ số quyền lực, tỷ lệ thâu tóm sớm, dữ liệu vòng 0 và vòng thâu tóm đầu tiên.

| N=500 | Khởi đầu | Kịch bản | Thâu tóm vòng 0–49 | V_A trung bình | V_C trung bình | Stuck trung bình | Vòng thâu tóm đầu, trung vị |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
|  | healthy | Baseline | 0.001 | 0.8009 | 0.1267 | 0.0725 | 268 |
|  | healthy | Cap + Depth | 0.008 | 0.8183 | 0.1268 | 0.0549 | 177 |
|  | healthy | Quadratic | 0.000 | 0.7975 | 0.1427 | 0.0598 | 436.5 |
|  | apathy high | Baseline | 0.617 | 0.2938 | 0.5731 | 0.1331 | 0 |
|  | apathy high | Cap + Depth | 0.728 | 0.2788 | 0.6702 | 0.0510 | 2 |
|  | apathy high | Quadratic | 0.608 | 0.3156 | 0.5893 | 0.0950 | 1 |

**Điểm cần sửa trong diễn giải cơ chế:** Cap + Depth **không tăng** `stuck_share` trung bình trong 50 vòng đầu; nó thấp hơn Baseline ở cả hai khởi đầu N=500. Với `apathy_high`, Cap + Depth đi cùng `V_C` cao hơn và `V_A` thấp hơn trong cửa sổ này. Với `healthy_start`, `V_A` của Cap + Depth ban đầu còn cao hơn Baseline, dù thâu tóm hậu kỳ nhiều hơn. CSV hiện tại không ghi lần thử đại biểu bị từ chối vì cap/depth hay đích đến cuối của từng phiếu D, nên các bảng này **không chứng minh** giả thuyết “tràn phiếu từ A sang C” hoặc một cơ chế nhân quả duy nhất.

So sánh N=500 với N=1000 cho thấy tỷ lệ thâu tóm khác nhau, nhưng hai quy mô có số seed khác nhau (20 và 10); dữ liệu hiện có chưa xác định được nguyên nhân là phương sai cá mập giảm.
