# Bàn giao Phase 6.1 — hoàn thiện sau kiểm toán

## Phạm vi và kết quả

Phase 6.1 chỉ sửa tài liệu, giao diện đọc kết quả và kiểm thử hiện vật. Không chạy lại batch mô phỏng Giai đoạn 3, 5 hoặc 6; không cài thêm gói. Các kiểm thử giao diện hiện có vẫn chạy mô phỏng smoke nhỏ, độc lập với batch đã khóa.

- `REPORT.md`: hạ mức khẳng định RQ3/H3, ghi độ nhạy Holm 16 phép thử (p điều chỉnh 0,28125 cho capture tại Pareto 0,80), nêu trần capture 1,000, phạm vi $O(N)$/$O(N^2)$, bổ sung thư mục tham khảo và giới hạn dấu vết commit lúc chạy Giai đoạn 6.
- `README.md`: đường kiểm chứng mặc định dùng mẫu Snapshot đã lưu và kiểm checksum ngoại tuyến; các lệnh tính lại batch được đánh dấu tùy chọn. Sửa họ Holm, hướng dẫn cổng Streamlit dự phòng.
- `MATH_SPEC.md`: đánh dấu phát biểu Snapshot cũ là lịch sử và phân biệt độ phức tạp các luật định tuyến.
- `app.py`: mục C trong tab nghiên cứu đọc trực tiếp Bảng 05–06 và Hình 08–09; Bảng 05 có cửa sổ vòng 0, vòng 0–49 và vòng 800–999; Bảng 06 lọc theo chỉ số và luôn hiển thị p Holm. Có nút tải CSV/PNG/REPORT. Tab mô phỏng có preset N=100, T=100 chỉ chọn tham số; tab mạng giải thích Nakamoto thấp.
- `tests/test_phase6_deliverables.py`: kiểm tra hiện vật, DPI PNG, liên kết nội bộ và các số trọng yếu giữa REPORT và CSV. Kiểm thử AppTest được bổ sung; hai test cũ dùng nhãn nút để không phụ thuộc vị trí sau khi thêm preset.

## Toàn vẹn chứng cứ

Đã tính SHA-256 riêng từng tệp trước khi sửa và sau lượt kiểm thử cuối cho 288 tệp: 3 tệp trong `data/`, 270 tệp trong `results/raw/`, 6 CSV `table01`–`table06` và 9 PNG `fig01`–`fig09`. **288/288 hash trùng nhau; không có tệp thêm, mất hoặc đổi nội dung trong tập này.** Bảng dưới ghi đủ 16 hiện vật được brief yêu cầu:

| Hiện vật | SHA-256 trước | SHA-256 sau |
| --- | --- | --- |
| `data/snapshot_sample.csv` | `c3a56a0665389e5a6235e454e057a2f79534f63815e7f25619888e829db9d38a` | `c3a56a0665389e5a6235e454e057a2f79534f63815e7f25619888e829db9d38a` |
| `results/tables/table01_main_summary.csv` | `00460382d14917dc1f3897cc633ba2ec52300f2133778b2a303ca2577ef140a6` | `00460382d14917dc1f3897cc633ba2ec52300f2133778b2a303ca2577ef140a6` |
| `results/tables/table02_paired_tests.csv` | `2c578041006a765bd73309658d4e43ced511c5a365230643c647318abea878e9` | `2c578041006a765bd73309658d4e43ced511c5a365230643c647318abea878e9` |
| `results/tables/table03_early_mechanism.csv` | `c3d69acadd121427cd27c566f7b2838e98a05e2daa125a264af56457069b9dac` | `c3d69acadd121427cd27c566f7b2838e98a05e2daa125a264af56457069b9dac` |
| `results/tables/table04_snapshot_sensitivity.csv` | `6b4b78fb7d47bbbeb7682bb67efe1bc00ead79ca942f9e0cb205d0ef802a4af3` | `6b4b78fb7d47bbbeb7682bb67efe1bc00ead79ca942f9e0cb205d0ef802a4af3` |
| `results/tables/table05_mechanism_ablation.csv` | `4076bc9ba4f67f3033b406f78b959dfea971555f798d8a07b0f62723bd5f5176` | `4076bc9ba4f67f3033b406f78b959dfea971555f798d8a07b0f62723bd5f5176` |
| `results/tables/table06_decoupling_boundary.csv` | `4c61d4f8a63c793e0be5f00df64edc7d0675db6335bc2057f5820f94f7487bba` | `4c61d4f8a63c793e0be5f00df64edc7d0675db6335bc2057f5820f94f7487bba` |
| `results/figures/fig01_simplex_default.png` | `f912c3a573e151d6cae37550e499218ee107af146cbf999e3583c739cf5720da` | `f912c3a573e151d6cae37550e499218ee107af146cbf999e3583c739cf5720da` |
| `results/figures/fig02_simplex_sweep_alpha.png` | `0804cbf0dce3c023b85e74307e918efb9310008742132f5fee7386437e8da533` | `0804cbf0dce3c023b85e74307e918efb9310008742132f5fee7386437e8da533` |
| `results/figures/fig03_ode_sensitivity_basin.png` | `fc62fe1042147147560cc9ced19e247fbd68b7001f2e276ac701f56de1919e1e` | `fc62fe1042147147560cc9ced19e247fbd68b7001f2e276ac701f56de1919e1e` |
| `results/figures/fig04_network_trajectories_main.png` | `9eab1d5ab5e7463ed737e1b91b4679c829d6a38419e6a5ed905bc7f7c9fe68d0` | `9eab1d5ab5e7463ed737e1b91b4679c829d6a38419e6a5ed905bc7f7c9fe68d0` |
| `results/figures/fig05_bimodality_paired_seeds.png` | `c78a5e511635a4a17383d59f73c3cc482d6319ef7d7c016fd66dd7a7a6106eae` | `c78a5e511635a4a17383d59f73c3cc482d6319ef7d7c016fd66dd7a7a6106eae` |
| `results/figures/fig06_concentration_and_early_mechanism.png` | `eb8301572ad385947e6065358f9af061e2a3b03d4ece2c7fd85af6bc5455b3df` | `eb8301572ad385947e6065358f9af061e2a3b03d4ece2c7fd85af6bc5455b3df` |
| `results/figures/fig07_scale_robustness.png` | `b07de60f357aed67a13132625a1486105300a2137e3ff6f3fbe751c12577b737` | `b07de60f357aed67a13132625a1486105300a2137e3ff6f3fbe751c12577b737` |
| `results/figures/fig08_mechanism_ablation_routing.png` | `3b62910be5e36139e0e9dd5fcb4d61390f8b76476d231312199f7c8a9ec775db` | `3b62910be5e36139e0e9dd5fcb4d61390f8b76476d231312199f7c8a9ec775db` |
| `results/figures/fig09_decoupling_boundary.png` | `7a5df083bd2453d81fbf352127940097fd39e54aec71933daa785f71ee903f8e` | `7a5df083bd2453d81fbf352127940097fd39e54aec71933daa785f71ee903f8e` |

Ngoài 16 tệp trên, `data/snapshot_meta.json` giữ SHA-256 `5a55114a3bcb21004aab8c8d3be045a34d9629e4f3fb69ec40c0079223e8fdda` và `results/raw/phase6_run_meta.json` giữ SHA-256 `bddbefaf45be2196539d4dd1a92f0a4cca9371793dad06795f66b258da0a6043` trước/sau. Việc so sánh 270 tệp raw cũng bao gồm `phase6_seed_windows.csv` và các trajectory đã lưu.

## Xác minh

- `.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider`: **70 passed in 14.29s**.
- `.venv\Scripts\python.exe -B -m pip check`: **No broken requirements found**.
- `git diff --check`: không có lỗi khoảng trắng; Git chỉ báo sẽ chuẩn hóa LF thành CRLF khi thao tác tiếp.
- Kiểm tra trình duyệt tại cổng 8502: tiêu đề **DAO Governance Lab**; mục C hiện sáu luật, cửa sổ early, bảng bốn mức, Hình 08–09 và nút tải. Bảng HTML cố định nằm trong viewport 1280 px; cột cuối và p Holm không bị khuất. Cổng 8502 đã được dừng sau khi kiểm tra.

Lệnh kiểm tra mẫu Snapshot ngoại tuyến trong `README.md`: **Snapshot checksum OK**.

## Git và giới hạn còn lại

HEAD trước khi hoàn thiện: `c175956bd1c5546ccae97132afced9e3f0e9f78f`. Repo không cấu hình danh tính Git cục bộ; commit Phase 6.1 dùng cùng tác giả `Codex <codex@localhost>` như lịch sử dự án, thông qua cấu hình chỉ áp dụng cho lệnh commit. Xem `git log` và tag `phase6.1-closure` để xác định commit bàn giao; không gán nhầm các thao tác lập trình cho tài khoản cá nhân.

Metadata Giai đoạn 6 vẫn ghi HEAD cũ tại lúc chạy và không lưu hash cây mã chưa commit; ghi chú mới minh bạch giới hạn này, không tái tạo được dấu vết lịch sử đã thiếu. Kết quả quét bốn mức vẫn là thăm dò theo họ Holm đã công bố; không có ngưỡng liên tục hay bằng chứng thông đồng thực tế của Arbitrum.
