# MATH_SPEC.md (v1.0)

### 1. Tổng quan & Phân tách Hai Tầng Mô hình
Dự án gồm hai tầng mô hình bổ trợ nhau:
- **Tầng 1 (Analytical ODE — Well-mixed Population):** Quần thể vô hạn đồng nhất (mọi thành viên có trọng số bằng nhau), biến trạng thái $x = (x_A, x_D, x_C) \in \Delta_2$ với $x_A, x_D, x_C \ge 0$ và $x_A + x_D + x_C = 1$. Đây đồng thời là tỷ lệ ví và tỷ lệ quyền lực danh nghĩa.
- **Tầng 2 (Network Simulation — Heterogeneous Population):** Quần thể hữu hạn $N$ ví trên đồ thị Scale-Free với phân phối token bất bình đẳng (Power-law/Pareto). Khi đó $x_i^{\text{count}}$ (tỷ lệ số ví), $x_i^{\text{token}}$ (tỷ lệ token nắm giữ) và $x_i^{\text{eff}}$ (tỷ lệ quyền biểu quyết hiệu dụng sau ủy quyền) tách rời nhau. Sự sai lệch giữa Tầng 1 và Tầng 2 chứng minh tác động của bất bình đẳng token và cấu trúc mạng ủy quyền.

---

### 2. Mô hình Toán học Tầng 1 (Replicator Dynamics)

#### 2.1. Phân bổ quyền biểu quyết hiệu dụng (Smooth Well-mixed Delegation)
Trong một vòng bỏ phiếu, mỗi cử tri ủy quyền ($D$) thực hiện ủy quyền với tỷ lệ tham gia $\gamma \in (0, 1]$. Xác suất một nút $D$ ủy quyền thành công cho đại biểu trung thực ($A$) hoặc kẻ thông đồng ($C$) lần lượt là:
$$\psi_A(x) = \frac{x_A}{x_A + \alpha x_C + \eta x_D}, \qquad \psi_C(x) = \frac{\alpha x_C}{x_A + \alpha x_C + \eta x_D}$$
trong đó:
- $\alpha > 0$: hệ số hấp dẫn/vận động hút ủy quyền của phe $C$ so với phe $A$ ($\alpha = 1$: trung tính; $\alpha > 1$: phe $C$ tích cực vận động/hối lộ hút phiếu từ $D$).
- $\eta > 0$: hệ số ma sát ủy quyền (xác suất tương đối để một $D$ trỏ vào một $D$ khác tạo thành chuỗi bế tắc/chu trình làm đóng băng phiếu). Do $\eta > 0$, mẫu số luôn dương nghiêm ngặt trên toàn bộ $\Delta_2$ (không bao giờ chia cho 0 tại đỉnh $x_D = 1$).

Quyền biểu quyết hiệu dụng của hai phe $A$ và $C$, và tổng quyền biểu quyết tham gia:
$$V_A(x) = x_A + \gamma x_D \psi_A(x)$$
$$V_C(x) = x_C + \gamma x_D \psi_C(x)$$
$$V_{\text{tot}}(x) = V_A(x) + V_C(x)$$

#### 2.2. Hàm xác suất kết cục trơn (Smooth Quorum & Majority Capture)
Để hàm lợi ích khả vi vô hạn ($C^\infty$) trên toàn bộ $\Delta_2$ (xử lý trơn tru cả biên ngưỡng đa số và vùng không đủ túc số), định nghĩa hàm logistic $\sigma(z) = \frac{1}{1 + e^{-z}}$:
- **Xác suất đạt túc số tối thiểu (Quorum activation):**
  $$Q(x) = \sigma\left(\kappa_q (V_{\text{tot}}(x) - q)\right)$$
  với $q \in (0, 1)$ là ngưỡng túc số tối thiểu và $\kappa_q > 0$ là độ dốc.
- **Xác suất phe $C$ thâu tóm thành công ($p_C$) và xác suất đề xuất tốt thắng ($p_A$):**
  Với ngưỡng đa số $\tau = 0.5$ (tương đương $V_C > V_A$), định nghĩa:
  $$p_C(x) = Q(x) \cdot \sigma\left(\kappa \left(V_C(x) - \frac{\tau}{1-\tau} V_A(x)\right)\right)$$
  *(Tại $\tau = 0.5$, biểu thức trong ngoặc gọn thành $V_C(x) - V_A(x)$).*
  $$p_A(x) = Q(x) \cdot \left(1 - \sigma\left(\kappa \left(V_C(x) - \frac{\tau}{1-\tau} V_A(x)\right)\right)\right)$$
- **Quy ước biên & hòa phiếu (ODE):**
  - Khi $V_C = V_A$ (đúng ngưỡng 50%): $\sigma(0) = 0.5 \implies p_C = p_A = 0.5 Q(x)$.
  - Khi $x_D = 1$ ($V_{\text{tot}} = 0 < q$): $Q(x) = \sigma(-\kappa_q q) \approx 0 \implies p_A \approx 0, p_C \approx 0$ (DAO bế tắc, không có lợi ích công cũng không bị rút ruột).

#### 2.3. Hàm Payoff tường minh (Cùng đơn vị lợi ích chuẩn hóa trên mỗi vòng)
Mọi thành viên đều là token holder nên cùng hưởng lợi ích công $B$ khi đề xuất tốt thắng ($p_A$) và cùng chịu thiệt hại hệ thống $-L$ khi DAO bị rút ruột ($p_C$). Ngoài ra:
- Tổng chiến lợi phẩm rút ruột $R$ được chia cho nhóm thông đồng theo hàm pha loãng $\frac{R}{x_C + \rho}$ (với $\rho > 0$ là tham số pha loãng/quy mô tối thiểu tránh nổ vô cực khi $x_C \to 0$).
- Cử tri $D$ chịu tổn thất đại diện (agency loss) $l_d (1 - \psi_A(x))$ khi phiếu của họ không đến được đại biểu trung thực $A$ (bị $C$ lạm dụng hoặc kẹt chu trình).

Công thức Payoff của 3 chiến lược:
$$u_A(x) = p_A(x) B - p_C(x) L - c_v$$
$$u_D(x) = p_A(x) B - p_C(x) L - c_d - l_d \left(1 - \psi_A(x)\right)$$
$$u_C(x) = p_A(x) B + p_C(x) \left(\frac{R}{x_C + \rho} - L\right) - c_k$$

#### 2.4. Hệ phương trình Replicator Dynamics
Không thêm đột biến ở Tầng 1 ($\mu_{\text{ODE}} = 0$, các đỉnh và cạnh của $\Delta_2$ là bất biến):
$$\dot{x}_i = x_i \left(u_i(x) - \bar{u}(x)\right), \quad i \in \{A, D, C\}, \quad \bar{u}(x) = \sum_{j \in \{A, D, C\}} x_j u_j(x)$$

#### 2.5. Bộ tham số mặc định & Miền quét nhạy cảm (Tầng 1)
Tất cả $B, L, R, c_v, c_d, c_k, l_d$ cùng đơn vị lợi ích chuẩn hóa/vòng:
- $B = 2.0$, $L = 3.0$, $R = 2.5$, $\rho = 0.25$
- $c_v = 0.40$, $c_d = 0.05$, $c_k = 0.60$, $l_d = 0.60$ (thỏa $c_k > c_v > c_d$ và $l_d > c_v - c_d$)
- $\gamma = 0.90$, $\alpha = 1.50$, $\eta = 1.00$
- $\tau = 0.50$, $\kappa = 20.0$, $q = 0.10$, $\kappa_q = 40.0$
- **Miền quét tham số (Sensitivity Sweeps):**
  - Chi phí bỏ phiếu $c_v \in [0.10, 0.70]$
  - Hệ số hút ủy quyền của phe thông đồng $\alpha \in [0.5, 3.0]$
  - Chiến lợi phẩm rút ruột $R \in [1.0, 5.0]$
- **Điều kiện đầu tiêu chuẩn để vẽ quỹ đạo:** Lưới điểm trong $\Delta_2$ + 3 điểm nhấn đại diện:
  1. Khởi đầu lành mạnh ít thông đồng: $(0.70, 0.20, 0.10)$
  2. Khởi đầu thờ ơ cao: $(0.25, 0.55, 0.20)$
  3. Khởi đầu cận ngưỡng tấn công: $(0.30, 0.40, 0.30)$

#### 2.6. Tiêu chuẩn tìm điểm cân bằng & Phân loại ổn định (LASE vs. ESS)
- **Tìm điểm cân bằng:** Quét tách biệt 3 miền: (i) 3 đỉnh; (ii) 3 cạnh (giải bài toán 1D trên mỗi cạnh); (iii) nội miền $\text{int}(\Delta_2)$ (khởi tạo đa điểm bằng `scipy.optimize.root` / `least_squares` giải $u_A = u_D = u_C$).
- **Phân loại LASE (Locally Asymptotically Stable Equilibrium):** Xét hệ rút gọn 2D theo $(x_A, x_C)$ với $x_D = 1 - x_A - x_C$, tính ma trận Jacobian $J(x^*)$ (giải tích hoặc sai phân trung tâm độ chính xác cao):
  - Nếu mọi trị riêng có $\text{Re}(\lambda_i) < -\epsilon_{\text{tol}}$ (với $\epsilon_{\text{tol}} = 10^{-7}$): phân loại là **LASE**.
  - Nếu có ít nhất 1 trị riêng $\text{Re}(\lambda_i) > \epsilon_{\text{tol}}$: **Unstable / Saddle**.
- **Kiểm định ESS (Evolutionarily Stable Strategy — Population Game Definition):**
  Một điểm cân bằng $x^*$ chỉ được gắn nhãn **ESS** nếu thỏa mãn điều kiện xâm nhập cục bộ: tồn tại bán kính $\delta > 0$ sao cho với mọi trạng thái lân cận $y \in \Delta_2 \setminus \{x^*\}$, $\|y - x^*\| < \delta$:
  $$(x^* - y) \cdot u(y) > 0$$
  Kiểm chứng bằng lưới lấy mẫu mật độ cao trên hình cầu/cung bán kính $\delta \in \{10^{-4}, 10^{-3}, 10^{-2}\}$ cắt với $\Delta_2$. Trong báo cáo và output CSV phải ghi rõ hai cột riêng: `is_lase` và `is_ess`.

---

### 3. Quy ước Chốt cứng cho Tầng 2 (Để đồng bộ sẵn cho Giai đoạn 2 & 3)
1. **Đồ thị & Quy tắc chu trình ủy quyền:**
   - Khởi tạo mạng vô hướng Scale-Free bằng `nx.barabasi_albert_graph(N, m=4, seed=...)`, sau đó chuyển danh sách kề sang mảng NumPy cho vòng lặp mô phỏng.
   - Mỗi nút $D$ chỉ chọn tối đa 1 đại biểu (`out-degree <= 1`). Phân giải đồ thị chức năng trong $O(N)$ (đánh dấu 3 trạng thái).
   - **Quy tắc chu trình:** **Cycle Abstention (Đóng băng/Hủy phiếu trong chu trình)**. Mọi nút thuộc chu trình hoặc trỏ dẫn vào chu trình có quyền biểu quyết bị đóng băng trong vòng đó.
   - **Bất biến bảo toàn bắt buộc (`pytest`):**
     $$\sum_{v \in A \cup C} \text{VP}_{\text{eff}}(v) + \sum_{v \in \text{Stuck/Cycle}} w_v^{\text{vote}} = \sum_{v=1}^{N} w_v^{\text{vote}}$$
     (trong đó $w_v^{\text{vote}} = w_v$ ở Baseline/Cap-Depth và $w_v^{\text{vote}} = \sqrt{w_v}$ ở Quadratic).
2. **Kịch bản can thiệp cố định (không còn "hoặc"):**
   - `baseline.json`: $w_v^{\text{vote}} = w_v$, không giới hạn trần, không giới hạn độ sâu.
   - `cap_depth.json`: **Delegation Cap + Max Depth** cố định (`power_cap_ratio = 0.10` tổng $W$, `max_depth = 2`). Nếu ứng viên đại biểu đã chạm trần hoặc vượt độ sâu, nút $D$ thử ứng viên kế tiếp trong danh sách láng giềng tin cậy; nếu không còn ai hợp lệ thì phiếu bị đóng băng (abstention).
   - `quadratic.json`: **Quadratic Weighting** ($w_v^{\text{vote}} = \sqrt{w_v}$), giữ nguyên ủy quyền tự do để cô lập hiệu ứng giảm sức mạnh cá mập. *Giả định phạm vi:* 1 ví = 1 danh tính độc lập đã qua chống Sybil (Proof-of-Personhood).
3. **Ngưỡng thắng, Hòa phiếu & Đột biến trên Mạng:**
   - Tổng phiếu tham gia hiệu dụng $V_{\text{tot}} = V_A + V_C$. Đạt túc số nếu $V_{\text{tot}} \ge q \cdot \sum w_v^{\text{vote}}$ ($q = 0.10$).
   - Nếu không đạt túc số (gồm cả $V_{\text{tot}} = 0$): `outcome = "no_quorum"`, $p_A^{\text{net}} = 0, p_C^{\text{net}} = 0$.
   - Nếu đạt túc số: phe $C$ thâu tóm thành công **khi và chỉ khi** $V_C > 0.5 \cdot V_{\text{tot}}$ (đa số nghiêm ngặt; trường hợp hòa đúng $V_C = V_A$ thì không bị thâu tóm, đề xuất tốt thắng).
   - Cập nhật chiến lược bằng **Fermi Update Rule** ($\beta = 2.0$) kèm tỷ lệ khám phá nhỏ $\mu_{\text{net}} = 0.005$ mỗi vòng để kiểm tra tính kháng xâm nhập thực chất trên quần thể hữu hạn.
4. **Thống nhất mẫu số cho 4 chỉ số (`metrics.py`):**
   - `gini_active`: Gini tính trên tập đại biểu có $\text{VP}_{\text{eff}}(v) > 0$. Ghi nhận thêm `gini_all` tính trên toàn bộ $N$ ví. Khi $V_{\text{tot}} = 0 \implies \text{NaN}$.
   - `nakamoto`: Số lượng tối thiểu các đại biểu có $\text{VP}_{\text{eff}} > 0$ (xếp giảm dần) sao cho tổng quyền lực $> 0.5 \cdot V_{\text{tot}}$. Khi $V_{\text{tot}} = 0 \implies \text{NaN}$.
   - `shannon_entropy`: $-\sum_{v: \text{VP}_v > 0} p_v \log_2(p_v)$ với $p_v = \text{VP}_v / V_{\text{tot}}$ (kèm `shannon_entropy_norm` chia cho $\log_2 N$). Khi $V_{\text{tot}} = 0 \implies \text{NaN}$.
   - `capture_rate`, `active_turnout`, `no_quorum_rate`: Tỷ lệ vòng bị thâu tóm, tỷ lệ số ví chiến lược $A$, và tỷ lệ vòng không đạt túc số.
5. **Dữ liệu hiệu chuẩn (`data/snapshot_sample.csv`):**
   - Ghi rõ nguồn và bản chất cột dữ liệu là **Snapshot voting power distribution tại một đề xuất thực tế**, chỉ dùng để ước lượng tham số mũ Power-law ($\alpha_{\text{pareto}}$) cho bộ sinh token ban đầu.
   - Dòng trên ghi lại phạm vi thiết kế ban đầu. Addendum Giai đoạn 6 (v1.3) bên dưới thay cách sử dụng: lấy mẫu trực tiếp VP quan sát của ví đã bỏ phiếu, không truyền $\hat\alpha$ vào mô phỏng Snapshot.

---

---

## Phase 2 Addendum (v1.1) — Delegation engine and concentration metrics

Phần này bổ sung quy ước kỹ thuật cho Tầng 2; các công thức Tầng 1 và nội dung v1.0 ở trên giữ nguyên.

- **Mạng và token:** `nx.barabasi_albert_graph(n=N, m=4, seed=graph_seed)` chỉ dùng lúc khởi tạo; danh sách kề chuyển sang CSR `adj_indptr`/`adj_indices` kiểu `int32`. Sinh độc lập với bậc đồ thị bằng `rng.pareto(a=1.25, size=N) + 1`, rồi chuẩn hóa tổng token về 1. Mã chiến lược `0=A`, `1=D`, `2=C` (`int8`). Baseline và Cap/Depth dùng $w_v^{vote}=w_v$; Quadratic dùng $w_v^{vote}=\sqrt{w_v}$.
- **Chọn đại biểu:** Mỗi `D` tham gia với xác suất $\gamma=0.90$; nếu không tham gia, phiếu đóng băng. Trọng số chọn láng giềng là $w_v^{vote}$ cho `A`, $\alpha w_v^{vote}$ cho `C`, $\eta w_v^{vote}$ cho `D` với $\alpha=1.50$, $\eta=1.00$. `A/C` tự bỏ phiếu và có `depth=0`.
- **Baseline/Quadratic:** Mỗi `D` tham gia chọn đúng một láng giềng. Duyệt đồ thị chức năng bằng vòng lặp và ba trạng thái trong $O(N)$; chu trình, đuôi dẫn vào chu trình, hoặc chuỗi dẫn đến `D` không tham gia đều đóng băng. Chuỗi dẫn đến `A/C` cộng quyền lực vào đại biểu gốc.
- **Cap/Depth:** `cap=0.10 W_vote`, `max_depth=2`. Quyền lực tự thân của `A/C` luôn giữ nguyên dù lớn hơn cap. Mỗi `D` lấy mẫu thứ tự láng giềng có trọng số, không hoàn lại; hoán vị ngẫu nhiên thứ tự xử lý `D`. Theo các lượt, một nút chỉ gắn vào ứng viên **đã phân giải** nếu `depth[v]+1<=2` và `vp_eff[root[v]]+w_vote[u]<=cap`; ứng viên chưa phân giải được chờ, rồi bị bỏ qua ở lượt fallback cuối. Nút không tìm được ứng viên hợp lệ bị đóng băng. Cạnh chỉ trỏ tới nút đã phân giải nên không tạo chu trình mới.
- **Phạm vi độ phức tạp:** $O(N)$ ở dòng Baseline/Quadratic chỉ tính bước phân giải đồ thị chức năng sau khi chọn ứng viên. Deferred-pass của cap/depth có thể quét tối đa $N$ lượt qua tối đa $N$ nút, nên bước phân giải đó có chặn trên $O(N^2)$; CSR không làm mọi luật thành $O(N)$.
- **Bảo toàn:** $\sum_{r\in A\cup C} VP_{eff}(r)+stuck\_power=W_{vote}$. `vp_eff` của mọi nút `D` bằng 0.
- **Chỉ số:** Lưu `V_tot=sum(vp_eff)`, `active_delegate_count=count(vp_eff>0)`, `gini_active` trên đại biểu hoạt động, `gini_all` trên mọi ví, `nakamoto` với ngưỡng **lớn hơn nghiêm ngặt** $0.5V_{tot}$, `shannon_entropy` cơ số 2 và `shannon_entropy_norm=H/\log_2 N`. Khi `V_tot=0`, mọi chỉ số phân tán là NaN. Khi chỉ một đại biểu hoạt động, `gini_active=0` theo định nghĩa tập con nên phải đọc kèm `gini_all` và `active_delegate_count`.
- **Phạm vi Giai đoạn 2:** Chỉ phân giải ủy quyền và tính chỉ số cho từng vòng độc lập. Payoff mạng, Fermi update và chuỗi 1000 vòng có tiến hóa chiến lược thuộc Giai đoạn 3.

---

## Phase 3 Addendum (v1.2) — Network payoffs and evolutionary simulation

Giai đoạn 3 dùng mạng và quy tắc ủy quyền v1.1; tại mỗi vòng ghi trạng thái **trước** cập nhật chiến lược.

1. **Kết cục:** $V_A=\sum_{s_v=A}VP_{eff}(v)$, $V_C=\sum_{s_v=C}VP_{eff}(v)$, $V_{tot}=V_A+V_C$. Nếu $V_{tot}<qW_{vote}$ với $q=0.10$, `no_quorum` và $I_A=I_C=0$. Nếu đạt túc số và $V_C>0.5V_{tot}$, `capture` với $I_C=1$. Các trường hợp còn lại, kể cả hòa, là `good` với $I_A=1$.
2. **Payoff mạng:** $common=I_AB-I_CL$, $x_C^{count}=N^{-1}\sum_v\mathbf1[s_v=C]$. Nút `A`: $\pi_v=common-c_v$. Nút `D`: $\pi_v=common-c_d-l_d(1-reached_A[v])$, với $reached_A[v]=1$ chỉ khi `root[v]>=0` và chiến lược tại root là `A`. Nút `C`: $\pi_v=I_AB+I_C(R/(x_C^{count}+\rho)-L)-c_k$. Dùng $B=2,L=3,R=2.5,\rho=0.25,c_v=0.40,c_d=0.05,c_k=0.60,l_d=0.60$.
3. **Cập nhật đồng bộ từng phần:** Với mỗi nút rút một số đều $u$. Nếu $u<\mu_{net}=0.005$, đổi đều sang một trong hai chiến lược khác. Nếu $\mu_{net}\le u<\mu_{net}+\omega$ với $\omega=0.10$, chọn đều một láng giềng và bắt chước với xác suất $\operatorname{expit}(\beta(\pi_j-\pi_i))$, $\beta=2$. Các trường hợp khác giữ nguyên. Mọi so sánh đọc trạng thái/payoff cũ; kết quả ghi vào mảng mới.
4. **Ghép cặp seed:** Cùng một seed và chế độ khởi đầu, ba kịch bản dùng chung chính xác đồ thị BA, phân phối token Pareto và mảng chiến lược ban đầu. Chiến lược được gán số lượng nguyên gần tỷ lệ mục tiêu nhất, rồi hoán vị độc lập với token và bậc đồ thị. `healthy_start=(0.70,0.20,0.10)`, `apathy_high=(0.25,0.55,0.20)`.
5. **Ma trận:** Thí nghiệm chính $N=500,T=1000$, 20 seed, cả hai chế độ khởi đầu, 3 kịch bản (120 lượt chạy). Kiểm tra độ bền $N=1000,T=1000$, 10 seed, chỉ `apathy_high`, 3 kịch bản (30 lượt chạy). Dùng tối đa 4 tiến trình. Không dùng dữ liệu Snapshot giả; $\alpha_{pareto}=1.25$ cấu hình được.
6. **Lưu trữ:** CSV từng vòng theo `(experiment, init_regime, scenario)`; bảng mỗi seed có thống kê `all_` và `tail_` (vòng 800–999), bảng tổng hợp giữa các seed có mean/std/median/Q25/Q75, số quan sát hợp lệ cho chỉ số có NaN, và metadata thời gian chạy/cấu hình/phiên bản/git commit. Giai đoạn 4 mới vẽ hình từ các CSV này.

---

## Phase 6 Addendum (v1.3) — Đối chứng cơ chế và độ nhạy bất bình đẳng

**RQ1:** So với trạng thái không ủy quyền, ủy quyền tự do thay đổi quyền phiếu tham gia, tuyến D→A/C và xác suất thâu tóm trong mô hình thế nào? **RQ2:** Cap, Depth và fallback đóng góp gì vào phiếu kẹt và tuyến đến C? **RQ3:** Ở những mức bất bình đẳng được thử, cải thiện phân tán quyền phiếu bằng căn bậc hai có đi cùng giảm thâu tóm hậu kỳ không?

**Giả thuyết có thể bác bỏ:** H1: fallback giảm phiếu kẹt nhưng có thể tăng tuyến D→C; H2: tắt ủy quyền giảm thâu tóm khi sức hút C cao; H3: mức cải thiện tập trung và giảm thâu tóm không luôn đồng biến. Các mệnh đề này là câu hỏi trước thí nghiệm, không phải kết luận. Bốn mức bất bình đẳng là điểm thiết kế rời rạc, không đủ suy ra ngưỡng liên tục hay mệnh đề “điều kiện cần”.

Sáu quy tắc: `no_delegation` có gamma=0, mọi D bỏ phiếu trắng, root=-1 và giữ nguyên payoff; `baseline` và `quadratic` mỗi D chọn tối đa một láng giềng, lần lượt dùng w và sqrt(w); `cap_only` áp cap=0.10 tổng VP, không giới hạn độ sâu hữu hiệu (max_depth=N); `depth_only` giới hạn depth=2, cap=1.0 tổng VP; `cap_depth` áp cả hai. Ba quy tắc có ràng buộc dùng cùng thuật toán deferred-pass tới khi không còn gắn được nút nào, tối đa N lượt, rồi một lượt fallback. Quyền lực tự thân của A/C không bị cap. Các lần từ chối ứng viên do cap, depth, chưa phân giải được đếm riêng; đây là **số lần thử**, không phải số ví khác nhau.

`DelegationTelemetry` đo tỷ trọng trên tổng VP biểu quyết của mọi ví, cùng số lượng nút D đi đến A/C. `d_first_choice_*` nghĩa là cạnh trực tiếp được chấp nhận đúng ứng viên đầu tiên của D, phân nhóm theo **root cuối** A/C; `d_rerouted_to_*` nghĩa là cạnh trực tiếp là ứng viên sau. Chuỗi D dẫn vào D không tham gia được gộp cùng chu trình trong `stuck_cycle_share` của baseline/quadratic; `stuck_nonpart_share` chỉ là D tự không tham gia. Với cap/depth, D đã tham gia nhưng hết ứng viên hợp lệ là `stuck_exhausted_share`. Mọi nhóm D này phân hoạch tổng VP của D trong sai số 1e-12. Quy tắc không ràng buộc không có fallback.

6A: N=500, T=1000, 20 seed 0–19, hai chế độ đầu, sáu quy tắc; kiểm toán vòng 0 trước Fermi, cửa sổ đầu 0–49, hậu kỳ 800–999. 6B: N=500, T=1000, 10 seed 0–9, healthy_start, baseline/quadratic/no_delegation; Pareto alpha=2.00, 1.25, 0.80 và mẫu không hoàn lại VP của 832 ví đã bỏ phiếu trong một đề xuất Snapshot. Snapshot VP không phải toàn bộ người có quyền bỏ phiếu hay số dư token thô. Trong từng seed và mức, đồ thị, token, nhãn đầu và seed RNG vòng được ghép cặp; quyết định ngẫu nhiên từng vòng có thể lệch sau khi quy tắc khác nhau. Wilcoxon hai phía ở mức seed; Holm theo nhóm so sánh được ghi trong bảng. Thống kê ở 10/20 seed đo độ nhạy của mô hình, không chứng minh hành vi của DAO thật.

ODE chỉ phát biểu cho quần thể đồng nhất: ổn định Jacobian (`is_lase`) và điều kiện ESS lấy mẫu số (`is_ess`) là hai kết quả khác nhau. Can thiệp mạng không được diễn giải là dịch chuyển ESS của ODE.
