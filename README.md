# DAO Governance Lab

**Quyền lực, ủy quyền và thâu tóm trong quản trị DAO** — nghiên cứu thực nghiệm nối mô hình trò chơi tiến hóa ba chiến lược với mô phỏng mạng ủy quyền và giao diện khám phá kết quả.

![Giao diện chính của DAO Governance Lab](docs/images/dao-overview.png)

> **Phạm vi bằng chứng:** Mô hình hành vi, mạng tin cậy, chiến lược A/D/C và quá trình thâu tóm đều **giả lập**. Dữ liệu quan sát chỉ là `vote.vp` của **832 ví đã bỏ phiếu trong một đề xuất Snapshot**; đó không phải toàn bộ cử tri đủ điều kiện, số dư token gốc hay bằng chứng thông đồng thực tế.

## Câu hỏi nghiên cứu và kết quả chính

Khi cử tri có thể tự bỏ phiếu (**A**), ủy quyền (**D**) hoặc tham gia nhóm thâu tóm trong mô hình (**C**), quy tắc ủy quyền thay đổi đường đi của quyền phiếu và kết cục ra sao? Dự án kết hợp ODE replicator trên tam giác 2-simplex với mô phỏng mạng qua 1.000 vòng, so sánh theo seed ghép cặp và kiểm định thống kê.

Trong cấu hình VP Snapshot đã thử, quy tắc căn bậc hai cải thiện chỉ số phân bổ quyền lực, trong khi tỷ lệ thâu tóm hậu kỳ bằng **1,000** ở cả baseline và căn bậc hai trên 10 seed. Đó là hiện tượng **chỉ số tập trung và thâu tóm tách rời trong mô phỏng cụ thể**, không phải dự đoán kết cục của DAO thật. Xem [báo cáo và ma trận luận điểm–bằng chứng–giới hạn](REPORT.md), [đặc tả toán](MATH_SPEC.md), [Bảng 05](results/tables/table05_mechanism_ablation.md) và [Bảng 06](results/tables/table06_decoupling_boundary.md).

## Giao diện khám phá

| Màn hình | Việc có thể làm |
| --- | --- |
| **ODE và tam giác** | Thay tham số, chọn preset, xem quỹ đạo và điểm cân bằng trên Plotly simplex. |
| **Mạng ủy quyền** | Chạy một vòng với seed cố định, xem tuyến quyền phiếu, phiếu chưa phân giải, Gini và Nakamoto. |
| **Mô phỏng sống** | Chạy ba kịch bản ghép cặp nhỏ để quan sát diễn biến; preset nhanh chỉ minh họa một seed. |
| **Kết quả nghiên cứu** | Đọc bảng, hình, kiểm định và tải CSV đã lưu; kết quả Giai đoạn 6 là chỉ đọc. |

![Mạng ủy quyền, chỉ số và tuyến phiếu trong giao diện](docs/images/dao-network.png)

Ứng dụng **Streamlit chạy cục bộ**, không có smart contract, ví kết nối hay backend blockchain. Lớp giao diện gọi lõi mô phỏng trong `src/dao_egt/`; mở trang không tự chạy lại các batch nghiên cứu.

## Công nghệ và cấu trúc

| Thành phần | Công nghệ | Vai trò |
| --- | --- | --- |
| Mô hình và mô phỏng | Python 3.12, NumPy, SciPy, NetworkX | ODE, điểm cân bằng, đồ thị và chuyển trạng thái |
| Phân tích và hình báo cáo | pandas, Matplotlib | Tổng hợp CSV, kiểm định, hình 300 DPI |
| Giao diện | Streamlit, Plotly | Trang tương tác và đồ thị khám phá |
| Kiểm thử | pytest | Bất biến mô hình, dữ liệu và ứng dụng |

Phiên bản thư viện được khóa trong [requirements.txt](requirements.txt). `app.py` và `web_charts.py` là lớp trình bày; `scripts/` chứa lệnh tái lập; `configs/` lưu kịch bản; `data/` lưu mẫu Snapshot và provenance; `results/raw/`, `results/tables/`, `results/figures/` lưu bằng chứng; `docs/history/` lưu thiết kế và biên bản giai đoạn.

## Tái lập và xem kết quả

Phần dưới giữ đầy đủ lệnh kiểm tra và tái lập, cùng các giới hạn của từng phép suy luận. Thiết kế giao diện ban đầu ở [Phase 5 Design](docs/history/PHASE5_DESIGN.md); [biên bản Phase 6.1](docs/history/PHASE6_1_HANDOFF.md) ghi việc khóa hiện vật và checksum.

## Reproduce on Windows with Python 3.12

Run from the repository root. The eight pinned direct dependencies were installed from wheels and checked in a clean Python 3.12 environment on Windows. Streamlit and Plotly serve the local interactive app; Matplotlib remains for report figures. **For assessment of the locked submission, verify the saved artifacts without rerunning the experimental batches:**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -B -c "import sys; from pathlib import Path; sys.path.insert(0, 'src'); from dao_egt.snapshot_data import verify_saved_sample; verify_saved_sample(Path('data/snapshot_sample.csv'), Path('data/snapshot_meta.json')); print('Snapshot checksum OK')"
.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider
```

The following commands are **optional full recomputation** from the checked-in Snapshot sample. They write new outputs and are not needed to inspect or demo the submitted results. They require no Snapshot API access by default; `run_snapshot_calibration.py` and `run_phase6.py` verify the saved CSV checksum before using it.

```powershell

# Phase 1: analytical equilibria and basin estimates
.\.venv\Scripts\python.exe scripts\run_experiments.py

# Phase 2: optional machine-specific performance benchmark
.\.venv\Scripts\python.exe scripts\benchmark_phase2.py

# Phase 3: 150 paired-seed runs × 1000 rounds; about 3.5 minutes on the tested laptop
.\.venv\Scripts\python.exe scripts\run_phase3.py

# Phase 4: CSV-only analysis, then all seven figures
.\.venv\Scripts\python.exe scripts\analyze_phase4.py
.\.venv\Scripts\python.exe scripts\plot_results.py --phase1

# Phase 5: use the checked-in, checksum-verified voter-VP sample
.\.venv\Scripts\python.exe scripts\run_snapshot_calibration.py

# Phase 6: 6A mechanism ablation and 6B inequality sensitivity
.\.venv\Scripts\python.exe scripts\run_phase6.py
```

## Phase 5: observed voter VP and local web app

The checked-in sample is a **complete set of 832 votes** from the closed, public [Arbitrum Foundation proposal](https://snapshot.box/#/s:arbitrumfoundation.eth/proposal/0x83774601c51c3d35a5247d19dcef0651cde49aafa72e5eaf6f3f263411441e17) “AIP: Approve Release of Frozen ETH and ARB” (closed 2026-11-16). The Hub returned pages of 500 and 332 votes, all with positive finite VP and unique voter addresses. The source, checksum, field definition and descriptive tail fit are recorded in `data/snapshot_meta.json`; the observed values are in `data/snapshot_sample.csv`.

To refresh the same proposal or use another suitable closed proposal, then rerun the 10 paired seeds × 3 rules:

```powershell
.\.venv\Scripts\python.exe scripts\fetch_snapshot_data.py
.\.venv\Scripts\python.exe scripts\run_snapshot_calibration.py
```

The fetch script checks complete pagination, duplicate voters and sample integrity. A new proposal can be supplied with `--proposal-id`; it must have 600–2,500 public votes and at least 500 positive unique voters. Network or API failure raises an error and does not create a substitute sample. The experiment uses `healthy_start`, N=500, T=1000, seeds 0–9 and all three scenario configurations. It takes each seed's empirical VP sample **without replacement**, normalizes the total to one, and shares it across scenarios. Phase-3 CSVs are never overwritten.

Open the local dashboard:

```powershell
.\.venv\Scripts\streamlit.exe run app.py --server.address 127.0.0.1
```

Open the displayed `http://127.0.0.1:8501` URL and check that the page title is **DAO Governance Lab**. If port 8501 is occupied, add `--server.port 8502` to the command and open the displayed URL instead. The four lazily rendered tabs are **ODE và tam giác**, **Mạng ủy quyền**, **Mô phỏng sống**, and **Kết quả nghiên cứu**. The ODE tab shows an interactive Plotly simplex, equilibrium diagnostics and presets. The graph tab shows one simulated round and a route inspector. The live tab runs three paired scenarios at N=100–500 and T=100–1000; its quick-demo preset selects N=100 and T=100, a single illustrative seed rather than the report's 800–999 tail. The research tab presents the 150-run synthetic study, the 30-run Snapshot-voter-VP sensitivity study, and read-only Phase-6 mechanism/boundary evidence from Tables 05–06 and Figures 08–09. See [`docs/history/PHASE5_2_HANDOFF.md`](docs/history/PHASE5_2_HANDOFF.md) for earlier interaction notes.

To regenerate **only Phase-4 tables and fig03–fig07** from the CSV files already present, run the final two scripts without `--phase1`:

```powershell
.\.venv\Scripts\python.exe scripts\analyze_phase4.py
.\.venv\Scripts\python.exe scripts\plot_results.py
```

These two commands do not rerun the network simulation. The `--phase1` option regenerates fig01–fig02 by integrating the analytical ODE. The 1000-round experiment schedule and four-worker setting are in `configs/phase3_experiments.json`; all three scenario files contain their full parameter sets. `scripts/run_phase3.py --smoke` runs a small process-pool check under the workspace `work/` directory.

## Outputs

| Location | Contents |
| --- | --- |
| `results/raw/analytical_equilibria*.csv`, `analytical_basin_estimates.csv` | Phase-1 equilibrium and finite-grid sensitivity results |
| `results/raw/phase2_benchmark.csv` | One-thread delegation-plus-metrics timings |
| `results/raw/phase3_<experiment>_<regime>_<scenario>.csv` | Nine round-level network trajectories, 150,000 rows total |
| `results/raw/phase3_seed_summary.csv` | All-round and tail-round statistics for each of 150 runs |
| `results/raw/phase3_aggregate_summary.csv` | Nine group summaries across paired seeds |
| `results/raw/phase3_run_meta.json` | Runtime, configurations, worker count, versions, code commit |
| `results/tables/table01_main_summary.{csv,md}` | Mean ± SD and median [Q25–Q75] for all requested metrics |
| `results/tables/table02_paired_tests.{csv,md}` | Two-sided paired Wilcoxon tests and Holm-adjusted p-values |
| `results/tables/table03_early_mechanism.{csv,md}` | First-50, round-0, and first-capture diagnostics |
| `results/figures/fig01...fig07...png` | Seven 300 DPI report figures |
| `data/snapshot_sample.csv`, `snapshot_meta.json` | Complete observed voter VP for one proposal, validation metadata and tail fit |
| `results/raw/phase5_snapshot_*` | 30 separate empirical-VP sensitivity runs and run metadata |
| `results/tables/table04_snapshot_sensitivity.{csv,md}` | Paired Wilcoxon tests and matched-seed descriptive comparison |
| `results/tables/table05_mechanism_ablation.{csv,md}` | Static, early and tail routing ablations with paired tests |
| `results/tables/table06_decoupling_boundary.{csv,md}` | Four-level token-inequality sensitivity and paired tests |
| `results/figures/fig08...fig09...png` | Phase-6 routing and inequality figures, 300 DPI |
| `results/raw/phase6_seed_windows.csv`, `phase6_run_meta.json` | Paired seed summaries and run provenance |
| `results/raw/phase6_6A_*.csv.gz` | Per-round Phase-6 mechanism trajectories with routing telemetry |

The Wilcoxon tests omit paired NaNs and return p=1 when all differences are zero. Phase 3–5 use five-metric Holm families per specified experiment/regime/comparison. Phase 6A adjusts 26 metrics per `(regime, window, comparison)`; Phase 6B adjusts four metrics within each inequality level. If the 16 Phase-6B tests across all four levels are adjusted as one family instead, the adjusted p-value for capture at Pareto 0.80 is 0.28125 rather than 0.03125. The four-point sweep is exploratory. Seed-level variation is the unit of analysis; 200 rounds from one seed are not treated as 200 independent replicates.

## Interpretation limits

- `is_lase` is Jacobian-based local stability. `is_ess` is a finite directional probe and is not a universal mathematical proof.
- The Phase-1 basin fractions use 55 interior starts, a horizon of 120, and `x_C > 0.9` as the endpoint cutoff.
- In `quadratic`, using `sqrt(token_weight)` changes both direct voting weight and the attractiveness of a delegate under the agreed rule.
- The Phase-4 early diagnostics are observational. The round-level CSVs do not identify each failed cap/depth attempt or record `D`-to-`A` versus `D`-to-`C` routing. Consequently they cannot by themselves prove a particular routing mechanism caused capture.
- `gini_active` can be zero when only one delegate is active. Read it alongside `gini_all` and `active_delegate_count`.
- The interior saddle's `x_C` coordinate is an equilibrium coordinate, not a universal capture threshold.
- Snapshot `vote.vp` is recorded voting power of **wallets that voted on one proposal** under that proposal's strategy. It is not a census of all eligible wallets or guaranteed raw token balances. The sampled trust graph, A/D/C labels, payoffs, and strategy evolution remain synthetic.
- The fitted Pareto tail index uses the top 20% of observed positive VP (167 values), a continuous-Pareto MLE, a KS diagnostic and 200 seeded bootstrap replicates. It describes this sample and is **not** inserted into the simulations. In the observed sample, the largest ten VP values sum to 80.8% of total observed VP.
- In the 10-seed healthy-start sensitivity run, Baseline and Quadratic both have mean tail capture 1.000; Quadratic improves concentration metrics but does not prevent capture in this setup. The 10 seeds and one proposal do not support a general claim about real DAO outcomes.

## Ghi nhận

**Nguyễn Đình Tú** định hướng câu hỏi nghiên cứu, chọn phạm vi và nghiệm thu các giai đoạn. Việc triển khai mã, tài liệu và giao diện có sự hỗ trợ của AI. Các kết luận được giới hạn theo dữ liệu, cấu hình và kiểm định lưu trong repository.
