# Giai đoạn 5 — Báo cáo bàn giao

## Trạng thái ba cổng

| Cổng | Trạng thái | Bằng chứng |
| --- | --- | --- |
| Gate 1 · Snapshot | ĐẠT | Đề xuất Arbitrum đã đóng; 832/832 phiếu tải đủ qua hai trang 500+332; 832 ví VP dương, không trùng; CSV có SHA-256 trong metadata. |
| Gate 2 · Nhạy cảm theo VP quan sát | ĐẠT | 10 seed × 3 kịch bản × 1000 vòng, `healthy_start`, N=500; đầu vào cùng seed được ghép cặp; đầu ra `phase5_snapshot_*` tách khỏi Giai đoạn 3. |
| Gate 3 · Web | ĐẠT | Bốn tab Streamlit tải lười, ODE/đồ thị/ba mô phỏng sống/bảng và hình; AppTest và kiểm tra trực quan; `pytest_phase5.log` ghi 56/56 test đạt. |

## Nguồn dữ liệu

- Space: `arbitrumfoundation.eth`.
- Proposal: `0x83774601c51c3d35a5247d19dcef0651cde49aafa72e5eaf6f3f263411441e17` — “[Constitutional] AIP: Approve Release of Frozen ETH and ARB”. Đóng 2026-11-16 14:30 UTC.
- `data/snapshot_sample.csv` lưu `voter`, `vp`, `vote_id`, `created`. `data/snapshot_meta.json` lưu chiến lược `erc20-votes`, thời điểm tải, số trang, kiểm tra đầy đủ, định nghĩa VP và checksum. Đây là VP của người **đã bỏ phiếu**, không phải tổng thể ví nắm token của DAO.
- Đuôi trên ở phần vị 80: `xmin=243.2597`, 167 điểm, MLE Pareto liên tục `alpha_hat=0.3880`, bootstrap 95% CI `[0.3217, 0.4597]`, KS `0.1420`. Chỉ số này mang tính mô tả; mô phỏng dùng lấy mẫu trực tiếp VP quan sát và không thay tham số Pareto của Giai đoạn 3.
- Mười ví lớn nhất trong mẫu nắm 80,8% tổng VP quan sát. Đây là đặc trưng của mẫu người đã bỏ phiếu, không phải tỷ lệ của mọi ví đủ điều kiện.

## Kết quả 30 lượt chạy

Trung bình thâu tóm hậu kỳ (vòng 800–999): Baseline `1.0000`, Cap + Depth `0.9975`, Quadratic `1.0000`. Kiểm định Quadratic so với Baseline về thâu tóm có toàn bộ 10 cặp hòa, `p Holm=1`. Quadratic cải thiện Nakamoto (`3.1435 → 5.6595`), Gini all (`0.9862 → 0.9289`) và entropy chuẩn hóa (`0.3495 → 0.5296`), mỗi chỉ số `p Holm=0.009766` trong gia đình năm kiểm định. Kết quả chi tiết, gồm các cặp và dữ liệu Giai đoạn 3 dùng cùng 10 seed, nằm ở `table04_snapshot_sensitivity.md`.

Sự cải thiện chỉ số tập trung **không đồng nghĩa** giảm thâu tóm trong cấu hình này. Đồ thị BA, nhãn A/D/C ban đầu, payoff và động lực Fermi vẫn là giả lập. Một đề xuất và 10 seed không đủ để suy rộng ra kết quả quản trị tương lai của DAO thực.

## Chạy giao diện

Từ thư mục gốc repo, trên Windows:

```powershell
.\.venv\Scripts\streamlit.exe run app.py --server.address 127.0.0.1
```

Mở `http://127.0.0.1:8501`. Tab 1: ODE và simplex; Tab 2: đồ thị ủy quyền và soi đường đi; Tab 3: chạy ba kịch bản cùng seed với Pareto hoặc VP Snapshot; Tab 4: bảng và bảy hình nghiên cứu. Test trực tiếp N=80 ở Tab 2 và N=500, T=1000 ở Tab 3 đều hoàn tất.

Bản chỉnh UX sau nghiệm thu: mở tab ODE và đồ thị ủy quyền thấy ngay kết quả mặc định; banner có chú giải A/D/C; ODE có preset, tooltip và legend đầy đủ; tuyến ví được tô tím cạnh bộ soi. Tab mô phỏng đưa bảng kết quả lên trước biểu đồ và hiển thị tỷ lệ theo phần trăm. Tab bằng chứng tách 150 lượt giả lập khỏi 30 lượt dùng VP Snapshot, giới hạn kích thước hình và cho tải CSV/PNG gốc. Các bảng tóm tắt là lớp hiển thị, dữ liệu nghiên cứu gốc không bị sửa.

Lệnh tái lập dữ liệu và thí nghiệm:

```powershell
.\.venv\Scripts\python.exe scripts\fetch_snapshot_data.py
.\.venv\Scripts\python.exe scripts\run_snapshot_calibration.py
.\.venv\Scripts\python.exe -m pytest -q
```

Nếu Snapshot Hub thất bại, script sẽ báo lỗi và không tạo dữ liệu thực giả. Các tab dùng Pareto và kết quả Giai đoạn 3–4 vẫn hoạt động.
