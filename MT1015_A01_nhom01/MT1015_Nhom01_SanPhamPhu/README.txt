========================================================================
GÓI DỮ LIỆU VÀ SẢN PHẨM PHỤ (MỤC 4 — YÊU CẦU SẢN PHẨM NỘP)
========================================================================
Trường:   Đại học Bách khoa - ĐHQG TP.HCM
Học phần: Đại số tuyến tính (MT1015) — Lớp A01 — Năm học 2026–2027
Đề tài 1: Phân tích LU
GVHD:     Nguyễn Hữu Hiệp
Nhóm 01:  1. Bùi Nguyễn Ngọc Duy (2310446)
          2. Bùi Trọng Sang (2612355)
          3. Đào Nguyễn Gia Huy (2610574)
          4. Đoàn Minh Nhật (2611791)

------------------------------------------------------------------------
1. CẤU TRÚC THƯ MỤC
------------------------------------------------------------------------
MT1015_Nhom01_SanPhamPhu/
├── README.txt                                 (Tài liệu mô tả gói nộp)
├── src/
│   ├── luraw.py                               (Mã nguồn chính Python thuần, không dùng thư viện LU hay A^-1)
│   └── run_experiments_muc4.py                (Script tự động nạp data/ và kiểm chứng lại 5 kịch bản)
├── data/                                      [MỤC 4.1 — DATASET]
│   ├── test_scenarios.json                    (Tổng hợp 5 kịch bản kiểm thử A, b và kết quả kỳ vọng)
│   ├── scenario_1_ex31_{A,b}.csv              (Ví dụ 3.1: A = LU không hoán vị)
│   ├── scenario_2_ex32_{A,b}.csv              (Ví dụ 3.2: a11 = 0, PA = LU)
│   ├── scenario_3_singular_consistent_{A,b}.csv   (Hệ suy biến tương thích — vô số nghiệm)
│   ├── scenario_4_singular_inconsistent_{A,b}.csv (Hệ suy biến mâu thuẫn — vô nghiệm)
│   ├── scenario_5_small_pivot_{A,b}.csv       (Hệ phần tử trụ rất nhỏ ε = 10^-16)
│   ├── benchmark_n120_A.csv                   (Ma trận 120x120 chiếm ưu thế đường chéo, seed = 2026)
│   └── benchmark_n120_B_100rhs.csv            (100 vector vế phải b, kích thước 120x100, seed = 2026)
├── images/                                    [MỤC 4.2 — HÌNH ẢNH]
│   ├── fig1_pipeline_architecture.png         (Sơ đồ 4 tầng & quy trình giải Ax = b, 300 DPI)
│   ├── fig2_benchmark_n120.png                (Biểu đồ thời gian thực thi & tăng tốc n = 120, 300 DPI)
│   ├── fig3_plu_matrix_heatmap.png            (Trực quan hóa ma trận A, P, L, U cho Ví dụ 3.1 & 3.2)
│   └── fig4_terminal_output_demo.png          (Kết quả thực thi luraw.py trên Terminal cho Ví dụ 3.1 & 3.2)
└── results/                                   [MỤC 4.4 — FILE KẾT QUẢ]
    ├── verification_results.csv               (Bảng kết quả kiểm chứng 5 kịch bản: det, rank, ||PA-LU||_F, ||Ax-b||_2)
    ├── benchmark_n120_results.csv             (Bảng số liệu hiệu năng n = 120: số liệu báo cáo Bảng 5.2 & đo kiểm chứng)
    └── run_log.txt                            (Nhật ký chạy thực tế chương trình luraw.py cho cả 5 kịch bản)

------------------------------------------------------------------------
2. HƯỚNG DẪN CHẠY KIỂM CHỨNG NHANH
------------------------------------------------------------------------
Yêu cầu: Python 3.8+ (không cần cài thêm thư viện ngoài để chạy thuật toán cốt lõi).

- Chạy chế độ nhập tay từ bàn phím:
      python src/luraw.py

- Chạy tự động toàn bộ 5 kịch bản kiểm chứng từ thư mục data/:
      python src/run_experiments_muc4.py
