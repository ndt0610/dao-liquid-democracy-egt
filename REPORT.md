# Ủy quyền linh hoạt, bất bình đẳng quyền phiếu và rủi ro thâu tóm trong quản trị DAO

## Tóm tắt

Nghiên cứu xây dựng hai tầng: trò chơi tiến hóa ba chiến lược trong quần thể đồng nhất và mô phỏng bỏ phiếu trên mạng tin cậy hữu hạn. Ba câu hỏi nghiên cứu là: (RQ1) ủy quyền tự do thay đổi tham gia biểu quyết, tuyến quyền phiếu và thâu tóm so với không ủy quyền thế nào; (RQ2) cap, depth và fallback tác động ra sao; (RQ3) khi thay đổi bất bình đẳng token, cải thiện Nakamoto/Gini/entropy bằng trọng số căn bậc hai có đi cùng giảm thâu tóm không. Đóng góp của công trình là **thiết kế đối chứng cơ chế và tách riêng chất lượng phân bổ quyền phiếu khỏi kết cục bỏ phiếu**. Tại một mẫu 832 ví đã bỏ phiếu trong một đề xuất Snapshot, nghiên cứu trước Giai đoạn 6 quan sát được ba chỉ số phân tán cải thiện nhưng thâu tóm hậu kỳ của mô hình vẫn là 1,000 ở cả baseline lẫn quadratic [Bảng 04](results/tables/table04_snapshot_sensitivity.md). Đây là kết quả của mô phỏng dùng phân phối VP quan sát, không phải hành vi quản trị thực tế của Arbitrum.

## 1. Đặt vấn đề và phạm vi

Ủy quyền có thể kéo phiếu của người ít hoạt động vào quyết định nhưng đồng thời tập trung quyền biểu quyết ở đại biểu. RQ1–RQ3 và H1–H3 được cố định trong [MATH_SPEC v1.3](MATH_SPEC.md). H1 dự đoán fallback có thể giải cứu phiếu kẹt nhưng chuyển một phần sang C; H2 dự đoán không ủy quyền giảm thâu tóm khi sức hút C cao; H3 dự đoán cải thiện độ phân tán quyền phiếu không luôn đi kèm giảm thâu tóm. Dữ liệu được dùng để đánh giá, không để mặc định xác nhận các giả thuyết. Mệnh đề “phi tập trung là điều kiện cần” đòi hỏi bằng chứng ngoài thiết kế này và không được dùng như kết luận.

## 2. Nghiên cứu liên quan

[Fritsch, Müller và Wattenhofer](https://www.research-collection.ethz.ch/server/api/core/bitstreams/7f6e4d54-bafc-4816-844a-ea693dd8bbee/content) phân biệt sự tập trung quyền phiếu với việc các thực thể quyền lực thực sự đảo kết quả; quan sát của họ là động lực để tách chỉ số phân bổ khỏi kết cục. [Pahari và cộng sự](https://johnnatan-messias.github.io/pdf/papers/pahari-daos_icbc26.pdf) khảo sát 48 DAO và nhận diện đăng ký token, staking, ủy quyền có thể tập trung quyền lực; nghiên cứu này không nhận tính mới ở nhận xét ủy quyền có thể tập trung quyền lực. [Blockchain Decentralisation Index](https://lf-decentralized-trust-labs.github.io/labs/approved/blockchain-index.html) và [SoK: Blockchain Decentralization](https://arxiv.org/abs/2205.04256) đặt entropy, Gini, Nakamoto trong họ thước đo phi tập trung; ở đây ba chỉ số chỉ mô tả phân bổ VP hiệu dụng trong mô hình. [Snapshot Hub](https://docs.snapshot.box/) cung cấp dữ liệu phiếu công khai; một đề xuất được lưu cùng truy xuất, checksum, điều kiện lọc tại [snapshot_meta.json](data/snapshot_meta.json).

## 3. Mô hình và thiết kế

### 3.1. Tầng 1: quần thể đồng nhất

Trạng thái $x=(x_A,x_D,x_C)$ thuộc simplex, với $A$ bỏ phiếu trung thực, $D$ ủy quyền, $C$ thông đồng. Tỷ lệ chọn đại biểu là $\psi_A=x_A/(x_A+\alpha x_C+\eta x_D)$ và $\psi_C=\alpha x_C/(x_A+\alpha x_C+\eta x_D)$. Phiếu hiệu dụng $V_A=x_A+\gamma x_D\psi_A$, $V_C=x_C+\gamma x_D\psi_C$. Xác suất đạt túc số được làm trơn bằng sigmoid theo $V_A+V_C-q$; xác suất thâu tóm có điều kiện được làm trơn theo $V_C-\tau V_A/(1-\tau)$. Gọi $p_A,p_C$ là xác suất kết cục tốt và thâu tóm, các payoff là

$$u_A=p_AB-p_CL-c_v,\qquad u_D=p_AB-p_CL-c_d-l_d(1-\psi_A),$$
$$u_C=p_AB+p_C\bigl(R/(x_C+\rho)-L\bigr)-c_k.$$

Do đó $u_D-u_A=c_v-c_d-l_d(1-\psi_A)$; nếu $c_v-c_d>l_d$, $D$ hơn $A$ ngay cả khi $\psi_A=0$. Ở tham số mặc định, $0,35<0,60$, nên lợi thế này **không** được bảo đảm; trong đối chứng gamma=0 trên mạng, D có chi phí $c_d+l_d=0,65$ so với $c_v=0,40$ của A. Động lực là $\dot x_i=x_i(u_i-\bar u)$, $\bar u=\sum_jx_ju_j$. Cân bằng được tìm ở đỉnh, cạnh và nội miền; Jacobian hai chiều xác định ổn định tiệm cận cục bộ (`is_lase`), còn bất đẳng thức ESS chỉ được dò trên số hữu hạn trạng thái gần (`is_ess`, chứng cứ số). [Bảng cân bằng](results/raw/analytical_equilibria_default.csv) ghi hai cột riêng: đỉnh C và một điểm trên cạnh A–D được phân loại LASE và ESS theo dò số; điểm trong $x_C\approx0,3333$ là yên ngựa, không phải ngưỡng thâu tóm phổ quát. [Quét độ nhạy](results/raw/analytical_basin_estimates.csv) là tỷ lệ 55 điểm đầu hữu hạn đi đến $x_C>0,9$ tại thời gian 120, không phải xác suất dân số.

### 3.2. Tầng 2: mạng hữu hạn

Mạng tin cậy BA với $m=4$ được lưu CSR; token độc lập với bậc mạng, ban đầu sinh Pareto rồi chuẩn hóa. Nút D tham gia với gamma=0,90; sức hút láng giềng A, C, D lần lượt tỷ lệ với $w_v^{vote}$, $\alpha w_v^{vote}$, $\eta w_v^{vote}$ ($\alpha=1,5$). Baseline chọn một láng giềng; chu trình và chuỗi dẫn đến D không tham gia bỏ phiếu trắng. `cap_only`, `depth_only`, `cap_depth` dùng danh sách ưu tiên và deferred-pass, thử láng giềng tiếp theo nếu bị từ chối. `quadratic` dùng $w_v^{vote}=\sqrt{w_v}$ cho phiếu và sức hút, giả định mỗi ví là một danh tính không bị Sybil. `no_delegation` có gamma=0 và D bỏ phiếu trắng. [Mã phân giải](src/dao_egt/delegation_graph.py) lưu root, depth, VP hiệu dụng, phiếu kẹt và telemetry; [mô phỏng](src/dao_egt/simulation.py) cập nhật Fermi từng phần sau mỗi vòng. Kết cục thâu tóm khi đạt túc số và $V_C>0,5(V_A+V_C)$. `x_A_count` là tỷ lệ chiến lược A, **không phải** tỷ lệ cử tri thực tế đi bỏ phiếu; tham gia quyền phiếu đo bằng $(V_A+V_C)/W_{vote}$.

Các bất biến định tuyến tách tổng VP của D thành D→A, D→C, không tham gia, kẹt chu trình/chuỗi, và hết ứng viên. “Chọn đầu” nghĩa là cạnh trực tiếp được chấp nhận là ứng viên đầu tiên; root có thể là một nút khác ở cuối chuỗi. `reject_*` đếm lần thử, không đếm ví duy nhất. Ghép cặp dùng chung đồ thị, token, nhãn đầu và seed RNG trong một seed, nhưng kết quả rút số ngẫu nhiên từng vòng có thể phân kỳ sau khi quy tắc khác nhau. Phân tích suy luận dùng seed làm đơn vị, Wilcoxon hai phía và Holm theo nhóm ghi tại các bảng; các vòng trong một seed không được coi là mẫu độc lập.

Trong Giai đoạn 6, bộ phân giải cap/depth được sửa để chạy deferred-pass đến khi không gắn thêm nút (chặn trên N lượt) rồi fallback; bản Giai đoạn 3 dừng sớm theo `max_depth+1` lượt. Vì vậy `cap_depth` ở Bảng 05 là phiên bản thuật toán đã hiệu chỉnh; so sánh trực tiếp trị tuyệt đối với Bảng 01 cần lưu ý thay đổi này. Baseline và Quadratic giữ nguyên quy tắc cũ.

### 3.3. Dữ liệu và tái lập

Giai đoạn 3 gồm 150 chuỗi 1.000 vòng với N=500/1000; Giai đoạn 5 gồm 30 chuỗi với N=500 và 10 seed. Giai đoạn 6A dùng 20 seed, hai trạng thái đầu và sáu quy tắc; 6B dùng 10 seed, bốn mức phân phối và ba quy tắc. Trong mẫu Snapshot, VP của 832 ví bỏ phiếu có top 10 nắm 80,8%; ước lượng đuôi Pareto $\hat\alpha=0,388$ chỉ là mô tả 167 điểm trên đuôi và **không** được truyền vào mô phỏng Snapshot. Mẫu này không chứa ví đủ điều kiện nhưng không bỏ phiếu, mạng tin cậy, nhãn A/D/C hay chuỗi tiến hóa thật. Các lệnh tái lập nằm ở [README](README.md); 6A/6B chạy bằng `python scripts/run_phase6.py`. Mã kiểm chứng có thể chạy `python -m pytest -q`.

## 4. Kết quả

### 4.1. Tầng 1 và kết quả nền

Với tham số ODE mặc định, quét 55 điều kiện đầu cho tỷ lệ đi vào miền $x_C>0,9$ tại thời gian 120 là 35/55; tăng $c_v$ lên 0,70 cho 55/55 [quét độ nhạy](results/raw/analytical_basin_estimates.csv). Đây là mô tả lưới và chân trời hữu hạn. Ở mạng N=500, khởi đầu healthy, Quadratic giảm tỷ lệ thâu tóm hậu kỳ trung bình từ 0,9477 xuống 0,4930 với $p_{Holm}=0,005859$ [Bảng 01](results/tables/table01_main_summary.md), [Bảng 02](results/tables/table02_paired_tests.md). Ở apathy_high, trung bình giảm 0,9805 xuống 0,8300 nhưng $p_{Holm}=0,2108$. [Bảng 03](results/tables/table03_early_mechanism.md) từng cho thấy `cap_depth` ít phiếu kẹt hơn baseline ở 50 vòng đầu, song không ghi tuyến phiếu nên chưa giải thích được cơ chế. Tại N=1000, apathy_high, Quadratic có tỷ lệ thâu tóm hậu kỳ 0,5000 so với 0,8005 của Baseline; kiểm định ghép cặp ở 10 seed chưa xác nhận chênh lệch theo ngưỡng 0,05 ($p_{Holm}=0,3164$). [Hình 01–07](results/figures/) minh họa ODE, quỹ đạo và độ bền quy mô.

### 4.2. Đối chứng 6A

**RQ1.** Kiểm toán tĩnh vòng 0 ở `apathy_high` cho thấy `no_delegation` đưa 45,64% tổng VP vào phiếu hiệu dụng, so với 81,76% của baseline; `stuck_share` lần lượt 54,36% và 18,24% ($p_{Holm}=0,000050$ cho chênh lệch tham gia). D→C của baseline chiếm 18,83% tổng VP ban đầu; no-delegation bằng 0 theo định nghĩa. Trong 50 vòng đầu, tham gia hiệu dụng vẫn thấp hơn (65,83% so với 86,69%). Sau 1.000 vòng, `x_A_count` hậu kỳ của no-delegation là 0,328 so với 0,029; tức phần D ban đầu đã tiến hóa, nên không thể đọc khác biệt hậu kỳ như tác động thuần túy của việc khóa phiếu D. Tỷ lệ thâu tóm hậu kỳ no-delegation là 0,6000 so với 0,9805 ở baseline (chênh -0,3805), nhưng kiểm định rộng của Bảng 05 cho $p_{Holm}=0,1016$: **H2 chưa được xác nhận ở `apathy_high`**. Với `healthy_start`, các giá trị tương ứng là 0,02475 và 0,94775 ($p_{Holm}=0,000321$), ủng hộ H2 **trong cấu hình đó**. Hiệu ứng không ổn định giữa hai khởi đầu.

**RQ2.** Ở `apathy_high`, vòng 0 cho thấy stuck của baseline 18,24%, cap-only 10,91%, depth-only 4,93%, cap+depth 10,97%. Cap+depth đồng thời có trung bình 4,60 lần từ chối vì cap và 42,45 lần vì depth/vòng, trong khi cap-only có 5,20 và 0; depth-only có 0 và 41,60. Từ 50 vòng đầu, baseline stuck 13,31%, cap-only 7,31%, depth-only 3,52%, cap+depth 5,10%; depth-only làm giảm stuck nhiều nhất trong các quy tắc được thử. Phần D đi đến C qua ứng viên dự phòng ở cap+depth là 3,61% tổng VP trong cửa sổ đầu (baseline bằng 0); D→C tổng cộng 16,95% so với 14,81% baseline. Chênh lệch D→C tổng cộng chưa qua Holm ($p_{Holm}=0,9906$), còn chênh lệch stuck đã qua ($p_{Holm}=0,000191$). Thâu tóm sớm cap+depth cao hơn về trung bình (0,728 so với 0,617) nhưng $p_{Holm}=1$; hậu kỳ 0,9870 so với 0,9805, $p_{Holm}=1$. Dữ liệu **ủng hộ phần “fallback tồn tại và phiếu kẹt giảm” của H1, không chứng minh fallback gây tăng thâu tóm**. Vì thứ tự lựa chọn ngẫu nhiên của baseline và quy tắc ràng buộc không được ghép từng nút, không xác định chính xác mỗi phiếu được “cứu khỏi chu trình” trong một phản thực cá thể. [Bảng 05](results/tables/table05_mechanism_ablation.md), [Hình 08](results/figures/fig08_mechanism_ablation_routing.png).

### 4.3. Độ nhạy bất bình đẳng 6B

Bốn mức có Gini token đầu trung bình 0,312 (Pareto 2,00), 0,558 (1,25), 0,850 (0,80), 0,986 (mẫu VP Snapshot); top 10 chiếm lần lượt 12,0%, 28,9%, 63,6%, 95,8% **trong mẫu 500 ví của mỗi seed**. Số 95,8% khác 80,8% của toàn bộ 832 ví quan sát vì mỗi seed lấy mẫu 500 ví không hoàn lại rồi chuẩn hóa lại.

Tại Pareto 2,00, Quadratic giảm thâu tóm trung bình 0,1995 nhưng $p_{Holm}=1$; các chỉ số tập trung cũng chưa được xác nhận sau Holm. Tại 1,25, chênh thâu tóm là -0,7000 trong 10 seed nhưng $p_{Holm}=0,0625$; kết quả này không phủ định kết quả 20 seed của Giai đoạn 3 vì cỡ mẫu và họ kiểm định khác nhau. Tại 0,80, Quadratic **vừa** giảm thâu tóm từ 0,9745 xuống 0,4915 ($p_{Holm}=0,03125$) **vừa** cải thiện Nakamoto (+48,18), Gini (-0,2205) và entropy (+0,2494), mỗi chỉ số $p_{Holm}=0,007812$. Tại mức VP Snapshot, Nakamoto tăng 3,1435→5,6595, Gini giảm 0,9862→0,9289 và entropy tăng 0,3495→0,5296 (mỗi $p_{Holm}=0,007812$), nhưng thâu tóm hậu kỳ bằng 1,000 ở cả hai quy tắc ($p_{Holm}=1$). Khác biệt giữa $p_{Holm}=0,007812$ ở đây và 0,009766 trong Bảng 04 do Bảng 06 hiệu chỉnh bốn chỉ số, Bảng 04 năm chỉ số.

**RQ3/H3:** Dữ liệu chứng minh có ít nhất một **điểm thiết kế** tách rời chỉ số và thâu tóm (mẫu VP Snapshot), đồng thời tại Pareto 0,80 hai nhóm chỉ số cải thiện cùng nhau. Dãy bốn điểm không cho xu hướng suy giảm đơn điệu và **không định vị được một ngưỡng tách rời**. Dạng mạnh của H3 nêu trong brief (càng bất bình đẳng càng mất tác dụng đều đặn) bị bác bỏ bởi kết quả Pareto 0,80. [Bảng 06](results/tables/table06_decoupling_boundary.md), [Hình 09](results/figures/fig09_decoupling_boundary.png).

## 5. Nhận định → Bằng chứng → Giới hạn

| Nhận định | Bằng chứng | Giới hạn |
| --- | --- | --- |
| Tầng ODE có nhiều miền hút dưới tham số mặc định | Bảng cân bằng, quét 35/55 điều kiện đầu | Lưới và thời gian hữu hạn; ESS chỉ là dò số |
| Quadratic giảm thâu tóm trong healthy N=500 của thí nghiệm nền | Bảng 01–02, Δ=-0,4548; $p_{Holm}=0,005859$ | 20 seed và mô hình tổng hợp, không suy ra DAO thực |
| Ở Snapshot VP, chỉ số phân tán tốt hơn không đi cùng giảm thâu tóm hậu kỳ trong 10 seed | Bảng 04; capture cả hai 1,000, $p_{Holm}=1$; Nakamoto/Gini/entropy $p_{Holm}=0,009766$ | Mẫu một đề xuất và mạng/học vẫn tổng hợp; không suy ra thông đồng thật |
| Tắt ủy quyền giảm VP tham gia ban đầu ở apathy_high | Bảng 05, 0,4564 so với 0,8176; $p_{Holm}=0,000050$ | So sánh tĩnh trong mô hình; D bỏ trắng theo quy tắc đã chọn |
| No-delegation giảm thâu tóm hậu kỳ mạnh ở healthy, chưa xác nhận ở apathy_high | Bảng 05, Δ=-0,9230; $p_{Holm}=0,000321$ và Δ=-0,3805; $p_{Holm}=0,1016$ | Động lực Fermi làm đổi thành phần chiến lược; không gán toàn bộ hiệu ứng cho phiếu vòng đầu |
| Cap/depth có rerouting sang C và ít phiếu kẹt hơn baseline trong apathy_high sớm | Bảng 05, cap+depth 3,61% VP D rerouted-to-C; stuck 5,10% so với 13,31%, $p_{Holm}=0,000191$ | Không chứng minh tuyến dự phòng gây tăng thâu tóm; capture sớm $p_{Holm}=1$ |
| Ở Pareto 0,80, Quadratic cải thiện phân tán và giảm capture cùng lúc | Bảng 06, capture Δ=-0,4830; $p_{Holm}=0,03125$; ba chỉ số tập trung $p_{Holm}=0,007812$ | 10 seed, một mức đầu; chống Sybil giả định |
| Ở mẫu VP Snapshot, ba chỉ số cải thiện nhưng capture bằng 1 ở cả hai quy tắc | Bảng 06; ba chỉ số $p_{Holm}=0,007812$, capture $p_{Holm}=1$ | Mẫu 500 từ 832 ví đã bỏ phiếu; không suy ra DAO thật hoặc ngưỡng liên tục |

## 6. Đóng góp cá nhân, giới hạn và kết luận

Phần có thể bảo vệ như đóng góp nghiên cứu của chủ dự án là câu hỏi về độ lệch giữa chỉ số phân bổ và kết cục, thiết kế đối chứng no-delegation/cap/depth/fallback, quy ước kiểm định và ranh giới suy luận. Việc định nghĩa câu hỏi, giả thuyết, tiêu chí bác bỏ và phê duyệt diễn giải là quyết định khoa học của chủ dự án; code và báo cáo là hiện thực hóa các quyết định đó. Tài liệu này không xác nhận quyền tác giả cá nhân cho những công đoạn chưa được ghi nhận độc lập.

Các hạn chế lớn: mô hình ba chiến lược giả định C thông đồng, không phát hiện liên minh trong dữ liệu thật; token và mạng độc lập theo thiết kế; sqrt(VP) cần chống Sybil; một mẫu Snapshot chỉ cung cấp VP của ví đã bỏ phiếu; 10/20 seed và bốn mức bất bình đẳng không xác định ngưỡng liên tục. 6A đo cơ chế trong **mô hình**; can thiệp mạng không dịch chuyển ESS của ODE. Kết luận chặt nhất là: tại mẫu VP Snapshot đã thử, chỉ số phân tán tốt hơn không đủ để hạ tỷ lệ thâu tóm của mô hình. Mọi kết luận cuối cùng cần đọc cùng bảng và [metadata Giai đoạn 6](results/raw/phase6_run_meta.json).
