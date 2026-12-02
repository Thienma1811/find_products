# BÁO CÁO PHÂN TÍCH KEYWORD PLANNER (VOLUME & CPC) VÀ XẾP HẠNG ƯU TIÊN 16 SẢN PHẨM KHÔNG BẢN QUYỀN

> **Người thực hiện:** Sub-Agent #4 (Keyword Planner Volume/CPC Analyst & 16-Product Priority Ranker)  
> **Đối tượng thụ hưởng:** Anh Dũng iu & AI Lead (`PLAN-bible-timeline-investment-audit.md`)  
> **Ngày kiểm toán:** 01/12/2026  
> **Nguồn dữ liệu kiểm chứng trực tiếp:**  
> - SQLite Master DB: [hunter_master.db](file:///d:/3.%20Drop/dropship-ads-hunter/data/hunter_master.db) (`78` candidates · `256` keywords)  
> - Thư mục inbox CSV GKP: [README_THA_FILE_GKP_VAO_DAY.txt](file:///d:/3.%20Drop/dropship-ads-hunter/data/gkp_inbox/README_THA_FILE_GKP_VAO_DAY.txt)  
> - Engine GKP 5 quốc gia Tier-1: [gads_top1_engine.py](file:///d:/3.%20Drop/dropship-ads-hunter/gads_top1_engine.py) & [server.py](file:///d:/3.%20Drop/dropship-ads-hunter/server.py)  
> - Nhật ký quét live Google Keyword Planner trên tài khoản **`384-322-8893`** (`26/11/2026`)

---

## TÓM TẮT ĐIỀU HÀNH (EXECUTIVE SUMMARY)

1. **Tình trạng dữ liệu Google Keyword Planner (GKP) & API Token trong hệ thống:**
   - **Thư mục `data/gkp_inbox/` & ổ đĩa:** Hiện **CHƯA có bất kỳ file `.csv`/`.tsv` export rời nào** từ Google Keyword Planner trong `d:\3. Drop\dropship-ads-hunter\data\gkp_inbox\` (chỉ có 1 file hướng dẫn `README_THA_FILE_GKP_VAO_DAY.txt`), `Downloads` hay `Desktop`. Hai file CSV trong `docs/` và `exports/` (`adamshistory_3520445342_full_clone_gads_editor.csv`, `adamshistory_3843228893_gads_editor_v2.csv`) là file **Google Ads Editor import chiến dịch**, không phải file Volume/CPC của Keyword Planner.
   - **Cấu hình Google Ads API Token:** Bảng `settings` trong cả 4 SQLite DB (`hunter_master.db`, `hunter.db`, `hunter_v2.db`, `hunter_v3_oneproduct.db`) đều có **`0` dòng (`[]`)**, không có file `.env` hay token OAuth2 nào. Như vậy **chưa cấu hình** `gads_developer_token`, `gads_customer_id`, `gads_client_id`, `gads_client_secret`, `gads_refresh_token` để kéo Keyword Planner qua API `v18`.
   - **Dữ liệu GKP THẬT đã có sẵn trong máy:** Dù chưa có file CSV rời trong `gkp_inbox/`, lịch sử hội thoại ngày `26/11/2026` đã mở trực tiếp giao diện **Google Keyword Planner trên tài khoản Google Ads đang chi tiêu `384-322-8893`** (`lyhue7885@gmail.com`, đơn vị tiền tệ `SGD`, quy đổi `1 SGD = 0.745 USD`) để lấy số liệu thật cho **Mỹ (US)** và **gộp 5 nước Tier-1 (US + CA + UK + AU + NZ)**. Bộ dữ liệu thật này gồm **51 từ khoá** được lưu cứng trong `gads_top1_engine.py` (`GKP_MULTI_GEO_VERIFIED_KEYWORDS`) và được `server.py::init_db()` đồng bộ tự động vào `hunter_master.db` cho duy nhất **`candidate_id = 1` (`adams-map-of-history`)** với nhãn `volume_source = 'gkp_csv'`!
   - **77/78 sản phẩm còn lại trong `hunter_master.db`** (`205/256` dòng `keywords`), bao gồm cả `id=12` (`amazingbibletimeline.com`), `id=52` (`biblehistorychart.com`) và toàn bộ 15/16 kèo không bản quyền khác, hiện **CHỈ LÀ SỐ ƯỚC TÍNH THAM CHIẾU (`volume_source = 'estimated'`)**.

2. **Phát hiện sai lệch CỰC KỲ QUAN TRỌNG cho `amazingbibletimeline.com` & `biblehistorychart.com`:**
   - Trong bảng `estimated` của `hunter_master.db`, `amazing bible timeline` được ước tính là **`6,600/tháng`** (CPC `$1.62`), `bible timeline chart` là **`9,900/tháng`** (CPC `$1.48`), và `bible timeline wall chart` là **`6,600/tháng`** (CPC `$1.52`).
   - **Đối chiếu với SỐ THẬT Google Keyword Planner (`384-322-8893`)**:
     - `amazing bible timeline` thực tế tại Mỹ chỉ có **`320/tháng`** (gộp 5 nước Tier-1 vẫn là **`320/tháng`**) — **thấp hơn 20.6 lần** so với số ước tính!
     - `amazing bible timeline chart` thực tế tại Mỹ chỉ có **`210/tháng`** (5 nước Tier-1: **`250/tháng`**).
     - `bible timeline chart` thực tế tại Mỹ là **`4,400/tháng`** (5 Tier-1: **`5,400/tháng`**), Top of Page Bid thật chỉ **`$0.24 – $0.72 USD`** (`SGD 0.32 – 0.97`), bằng một nửa mức CPC ước tính (`$1.48`).
     - `bible timeline wall chart` thực tế chỉ có **`30/tháng` tại Mỹ (`40/tháng` Tier-1)** — thấp hơn tới **165 – 220 lần** so với số ước tính!
     - **Cảnh báo gộp cụm Close Variants của Google Keyword Planner:** 4 từ khoá `bible timeline chart`, `biblical timeline chart`, `bible time line chart`, `biblical charts and timelines` đều trả về cùng một mốc `4,400 US / 5,400 Tier-1` vì Google gộp chúng vào **cùng 1 cụm đồng nghĩa**. Tổng cầu duy nhất (deduplicated) của toàn bộ nhóm từ khoá Bible Timeline chỉ vào khoảng **`~6,800 – 7,800 lượt/tháng` tại Mỹ (`~8,200 – 9,500` trên cả 5 nước Tier-1)** — nhỏ hơn ~2.5 lần so với cụm thương hiệu Adams (`~18,400` unique US / `~22,450` unique Tier-1).
     - Riêng cụm **`bible history chart`** (`biblehistorychart.com`): **CHƯA được đo trực tiếp** trong phiên GKP `384-322-8893` (hiện DB ghi `8,100` ở trạng thái `estimated`); từ khoá gần nhất đã có GKP thật là `bible history timeline chart` chỉ đạt **`170 US / 210 Tier-1`** và `chart of biblical history` đạt **`70 US / 90 Tier-1`**.

---

## PHẦN A — BÁO CÁO ĐẦY ĐỦ VOLUME SEARCH & GIÁ CPC (PHÂN TÁCH RÕ NGUỒN SỐ LIỆU)

### A.1. Kiểm toán Kho Dữ Liệu Hiện Có Trong `dropship-ads-hunter`

| Thành phần kiểm tra | Đường dẫn / Bảng | Kết quả kiểm chứng thực tế | Ghi chú kỹ thuật |
|---|---|---|---|
| **Google Ads API Token** | `hunter_master.db` (`settings`), `hunter.db`, `hunter_v2.db`, `hunter_v3_oneproduct.db`, `.env` | **Chưa cấu hình (`0` dòng)** | Cần `Developer Token`, `Customer ID`, `Client ID`, `Client Secret`, `Refresh Token` mới gọi được `v18 generateKeywordHistoricalMetrics`. |
| **Thư mục `data/gkp_inbox/`** | `d:\3. Drop\dropship-ads-hunter\data\gkp_inbox\` | **0 file `.csv`/`.tsv`** | Chỉ có `README_THA_FILE_GKP_VAO_DAY.txt`. |
| **Bảng `candidates`** | `hunter_master.db` (`78` bản ghi) | **`1` bản ghi `gkp_csv`** (`id=1`), **`77` bản ghi `estimated`** | `id=1` nhận dữ liệu GKP qua `server.py::init_db()` đồng bộ từ `gads_top1_engine.py`. |
| **Bảng `keywords`** | `hunter_master.db` (`256` từ khoá) | **`51` từ khoá `gkp_csv`** (`candidate_id=1`), **`205` từ khoá `estimated`** | `id=1` tổng `>=1,000/th` (Tier-1) = `67,500` (51 từ = `74,340`; riêng Mỹ 51 từ = `60,770`). |
| **Lịch sử Chrome GKP Live** | Session `326a2d29` (`26/11/2026`, TK **`384-322-8893`**) | **Đã kiểm chứng trực tiếp trên UI Keyword Planner** | Có đủ số đo **US-only** + **CA, UK, AU, NZ + 5 Tier-1 Total**, quy đổi theo tỷ giá TK **`1 SGD = 0.745 USD`**. |

> **Quy tắc tách nguồn bắt buộc trong toàn bộ bảng dưới đây:**
> - **`[GKP THẬT · DB gkp_csv]`**: Dữ liệu đo thật từ tài khoản `384-322-8893` (Nov 2025 – Oct 2026), đã nạp vào `hunter_master.db` (`candidate_id=1`).
> - **`[GKP THẬT · Nhật ký Live 384-322-8893]`**: Dữ liệu đo thật từ cùng phiên Keyword Planner `384-322-8893` ngày `26/11/2026` ở góc nhìn US-only (hoặc Tier-1), chưa đồng bộ hết vào SQLite `hunter_master.db`.
> - **`[ƯỚC TÍNH THAM CHIẾU · estimated]`**: Số hạt giống tham chiếu trong `seed_data.py` / `adams_hunter.py` (`volume_source = 'estimated'`), **KHÔNG phải** kết quả xuất từ Google Keyword Planner.

---

### A.2. Bảng 1 — Nhóm Từ Khoá `amazingbibletimeline.com` & `biblehistorychart.com` & Ngách Bible Timeline (DỮ LIỆU GKP THẬT `384-322-8893`)

#### 1A. Các từ khoá đã có số đo THẬT từ Google Keyword Planner (`384-322-8893`)

| # | Từ khoá | Nguồn xác thực | Volume US / tháng | CA / UK / AU / NZ | Volume 5 Tier-1 (DB `gkp_csv`) | Tăng trưởng 3M / YoY | Cạnh tranh | Top of Page Bid Low–High (`SGD`) | Top of Page Bid Low–High (`USD`) | Ghi chú cụm Close-Variant & Trạng thái |
|---:|---|---|---:|---|---:|---|---|---:|---:|---|
| 1 | `bible timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **4,400** | 260 / 170 / 170 / 400 | **5,400** | 0% / +23% | High | 0.32 – 0.97 | **$0.24 – $0.72** | **Cụm gốc A** (Exact/Phrase đều chung bucket `5,400` Tier-1). |
| 2 | `biblical timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **4,400** | 260 / 170 / 170 / 400 | **5,400** | 0% / +23% | High | 0.32 – 0.97 | **$0.24 – $0.72** | Cùng cụm Close-Variant với #1 (không cộng dồn). |
| 3 | `bible time line chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **4,400** | 260 / 170 / 170 / 400 | **5,400** | 0% / +23% | High | 0.32 – 0.97 | **$0.24 – $0.72** | Cùng cụm Close-Variant với #1 (biến thể tách chữ `time line`). |
| 4 | `biblical charts and timelines` | `GKP THẬT` (DB `gkp_csv` + Live) | **4,400** | 260 / 170 / 170 / 400 | **5,400** | 0% / +23% | High | 0.32 – 0.97 | **$0.24 – $0.72** | Cùng cụm Close-Variant với #1 (không cộng dồn). |
| 5 | `old testament timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **390** | 30 / 20 / 20 / 10 | **470** | -33% / +23% | High | 0.41 – 3.82 | **$0.31 – $2.85** | Bid trần cao đột biến (`$2.85`) do nhiều bên giáo dục/in ấn đấu giá. |
| 6 | `bible timeline chart with world history` | `GKP THẬT` (DB `gkp_csv` + Live) | **320** | 30 / 20 / 20 / 10 | **400** | +243% / -19% | High | 0.34 – 1.42 | **$0.25 – $1.06** | Khớp 100% tiêu đề sản phẩm của `amazingbibletimeline.com`. |
| 7 | `amazing bible timeline` | `GKP THẬT` (Live `384-322-8893` · chưa sync DB) | **320** | 10 / 10 / 10 / 0 | **320** | +52% / -18% (US) | Medium | 0.83 – 2.58 | **$0.62 – $1.93** | **Từ khoá Brand của `amazingbibletimeline.com`** — Volume thật chỉ `320`, KHÔNG phải `6,600`! |
| 8 | `simple bible timeline chart` | `GKP THẬT` (Live US `384-322-8893`) | **320** | — | — | -19% / -65% | High | 0.33 – 0.99 | **$0.25 – $0.74** | Chưa sync vào DB; ý định tìm biểu đồ dễ hiểu cho tự học. |
| 9 | `printable bible timeline` | `GKP THẬT` (Live US `384-322-8893`) | **320** | — | — | -33% / -46% | High | — | **—** | Tệp mua/tải file PDF tự in (hợp bán bản Printable Digital). |
| 10 | `bible timeline map` | `GKP THẬT` (DB `gkp_csv` + Live) | **210** | 20 / 10 / 20 / 0 | **260** | +182% / +182% | High | 0.35 – 0.90 | **$0.26 – $0.67** | Tăng trưởng mạnh +182% YoY, CPC rất mềm. |
| 11 | `amazing bible timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **210** | 20 / 10 / 10 / 0 | **250** | -50% / -50% (US)* | High | — (US Live) / 0.83–2.58* | **$0.62 – $1.92*** | *Ghi chú: Trên UI US live dòng này không hiện Bid; `gads_top1_engine.py` tham chiếu dải Bid từ `amazing bible timeline`. |
| 12 | `bible history timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **170** | 20 / 10 / 10 / 0 | **210** (DB) / 170 (Live T1) | +333% / +333% | High | 0.32 – 1.01 | **$0.24 – $0.75** | Cụm gần nhất có GKP thật của `biblehistorychart.com`. |
| 13 | `biblical historical timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **170** | 20 / 10 / 10 / 0 | **210** | +333% / +333% | High | 0.32 – 1.01 | **$0.24 – $0.75** | Cùng cụm Close-Variant với `bible history timeline chart`. |
| 14 | `bible prophecy timeline` | `GKP THẬT` (Live US `384-322-8893`) | **170** | — | — | -50% / -78% | High | — | **—** | Giao thoa với ngách Clarence Larkin (`Dispensational Truth`). |
| 15 | `biblical timeline from adam to present` | `GKP THẬT` (DB `gkp_csv` + Live) | **110** | 10 / 10 / 10 / 0 | **140** | +22% / +57% | High | 0.39 – 1.55 | **$0.29 – $1.15** | Ý định mua bản 6,000 năm (Adam tới hiện tại). |
| 16 | `chronological bible timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **110** | 10 / 10 / 10 / 0 | **140** | +22% / -35% | High | 0.34 – 1.11 | **$0.25 – $0.83** | Đánh đúng tệp thích sắp xếp theo niên đại thật. |
| 17 | `timeline of the books of the bible chart` | `GKP THẬT` (Live US `384-322-8893`) | **110** | — | — | 0% / 0% | High | 0.35 – 1.30 | **$0.26 – $0.97** | Hợp làm Order Bump / trang phụ lục. |
| 18 | `the timechart of biblical history` | `GKP THẬT` (DB `gkp_csv` + Live) | **90** | 10 / 0 / 10 / 0 | **110** | +100% / +56% | High | 0.24 – 0.97/1.24 | **$0.18 – $0.72 / $0.92** | Giá click rẻ (`$0.18–$0.92`). |
| 19 | `best bible timeline chart` | `GKP THẬT` (Live US `384-322-8893`) | **90** | — | — | +120% / -21% | High | 0.32 – 1.17 | **$0.24 – $0.87** | Khách đang so sánh trước khi chốt mua. |
| 20 | `biblical timeline chart free download` | `GKP THẬT` (Live US `384-322-8893`) | **90** | — | — | +∞ / -82% | Medium | — | **—** | Nên đưa `"free download"` vào Negative Keywords. |
| 21 | `chart of biblical history` | `GKP THẬT` (DB `gkp_csv` + Live) | **70** | 10 / 0 / 10 / 0 | **90** | +600% / +56% | High | 0.24–0.28 – 1.24 | **$0.18 – $0.92** | Đang tăng mạnh 3 tháng gần đây (+600%). |
| 22 | `free printable bible timeline chart` | `GKP THẬT` (Live US `384-322-8893`) | **70** | — | — | -18% / 0% | Low | — | **—** | Tệp tìm đồ miễn phí — cần phủ định khi bán hàng vật lý. |
| 23 | `world history chart in accordance with bible chronology` | `GKP THẬT` (Live US `384-322-8893`) | **70** | — | — | -50% / -50% | Medium | — | **—** | Tệp tìm biểu đồ đồng bộ lịch sử thế giới & Kinh Thánh. |
| 24 | `bible history timeline book` | `GKP THẬT` (DB `gkp_csv`) | **40** | 10 / 0 / 0 / 0 | **50** | +150% / +200% | High | 0.35 – 0.88 | **$0.26 – $0.66** | Đã ghi nhận CTR 40% trong search terms `384-322-8893`. |
| 25 | `timechart of biblical history` / `time chart of bible history` | `GKP THẬT` (Live US `384-322-8893`) | **50** | — | — | +40% / +75% | High | 0.27 – 0.58 | **$0.20 – $0.43** | CPC siêu rẻ. |
| 26 | `bible timeline rose publishing` | `GKP THẬT` (Live US `384-322-8893`) | **50** | — | — | +40% / +133% | High | 0.29 – 0.78 | **$0.22 – $0.58** | Từ khoá đối thủ *Rose Publishing* — nên cẩn trọng Trademark. |
| 27 | `bible and world history timeline chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **30** | 10 / 0 / 0 / 0 | **40** | +2,000% / +950% | High | 0.31 – 0.85 | **$0.23 – $0.63** | Tăng vọt +2,000% 3M do sóng quảng cáo mạng xã hội. |
| 28 | `bible timeline wall chart` | `GKP THẬT` (DB `gkp_csv` + Live) | **30** | 10 / 0 / 0 / 0 | **40** | 0% / -25% | High | 0.42 – 0.71 | **$0.31 – $0.53** | **Lệch lớn:** bản `estimated` trong DB `id=52` ghi `6,600` (`$1.52`), thực tế chỉ `30 US / 40 Tier-1`! |
| 29 | `fold out bible timeline book` | `GKP THẬT` (DB `gkp_csv`) | **30** | 10 / 0 / 0 / 0 | **40** | +300% / +450% | High | 0.34 – 0.86 | **$0.25 – $0.64** | Đúng 100% quy cách sách gập accordion. |
| 30 | `circular bible timeline` | `GKP THẬT` (Live US `384-322-8893`) | **30** | — | — | 0% / +100% | Medium | — | **—** | Đúng hình dạng **biểu đồ tròn** của `amazingbibletimeline.com`. |
| 31 | `world history chart bible chronology` | `GKP THẬT` (Live US `384-322-8893`) | **30** | — | — | 0% / -60% | High | 0.22 – 0.62 | **$0.16 – $0.46** | Long-tail giá rẻ. |
| 32 | `bible old testament timeline chart` / `biblical timeline old testament chart` / `bible prophecy timeline chart` | `GKP THẬT` (Live US `384-322-8893`) | **30** (mỗi cụm) | — | — | -33% ~ +50% | High | — | **—** | Nhóm long-tail chuyên đề Cựu Ước / Tiên tri. |
| 33 | `bible timeline with world history chart` | `GKP THẬT` (Live US `384-322-8893`) | **20** | — | — | +150% / -29% | High | 0.39 – 1.45 | **$0.29 – $1.08** | Biến thể của `bible timeline chart with world history`. |
| 34 | `timeline from adam to present` / `full bible timeline` | `GKP THẬT` (Live US `384-322-8893`) | **20** (mỗi cụm) | — | — | 0% / +100% ~ -50% | High/Med | 0.34 – 1.43 | **$0.25 – $1.07** | Long-tail 6,000 năm. |
| 35 | `world history timeline wall chart` / `ussher chronology chart` | `GKP THẬT` (Live `384-322-8893`) | **10** (mỗi cụm) | 10 / 10 / 10 / 0 | **20** | 0% / -50% | High/Med | — | **—** | Cụm Ussher Chronology (1650 Public Domain). |
| 36 | `bible world history chart` / `chronological chart of ancient modern and biblical history` / `adam timeline bible` | `GKP THẬT` (Live US `384-322-8893`) | **10** (mỗi cụm) | — | — | +100% ~ +200% | High | 0.33 – 2.78 | **$0.25 – $2.07** | Long-tail ngách. |

---

#### 1B. Đối chiếu cụm Brand cốt lõi Adams Map (`candidate_id = 1`, DB `gkp_csv` · GKP THẬT `384-322-8893`)

Bảng này trình bày toàn bộ cụm Brand chính của *Adams Map* trong `hunter_master.db` (`volume_source = 'gkp_csv'`) để Anh Dũng iu đối chiếu trực tiếp tỷ lệ cầu thị trường giữa **Adams Map** và **Amazing Bible Timeline / Bible History Chart**:

| # | Từ khoá Adams Map (DB `gkp_csv`) | Volume US | CA / UK / AU / NZ | Volume 5 Tier-1 (DB) | Tăng trưởng 3M / YoY | Top Bid Low–High (`SGD`) | Top Bid Low–High (`USD`) | Ghi chú cụm GKP |
|---:|---|---:|---|---:|---|---|---:|---|
| 1 | `adams map of history` | **8,100** | 720 / 480 / 590 / 10 | **9,900** | +514% / +4,554% | 0.30 – 0.71 | **$0.22 – $0.53** | Cụm Brand #1 (`adamsmapofhistory.com`). |
| 2 | `adams synchronological chart` | **8,100** | 720 / 480 / 590 / 10 | **9,900** | +514% / +4,554% | 0.30 – 0.71 | **$0.22 – $0.53** | Cùng cụm Close-Variant với #1. |
| 3 | `synchronological chart` | **8,100** | 720 / 480 / 590 / 10 | **9,900** | +514% / +4,554% | 0.30 – 0.71 | **$0.22 – $0.53** | Cùng cụm Close-Variant với #1. |
| 4 | `adams time chart` | **5,400** | 390 / 260 / 320 / 230 | **6,600** | +2,610% / +1,029% | 0.32 – 0.73 | **$0.24 – $0.54** | Cụm Brand #2 (tên SKU chủ lực). |
| 5 | `adams timechart` | **5,400** | 390 / 260 / 320 / 230 | **6,600** | +2,610% / +1,029% | 0.32 – 0.73 | **$0.24 – $0.54** | Cùng cụm Close-Variant với #4. |
| 6 | `adams chart of history` | **1,300** | 140 / 40 / 70 / 50 | **1,600** | +650% / +1,963% | 0.33 – 0.87 | **$0.25 – $0.65** | Cụm độc lập. |
| 7 | `adams time chart 3.0` | **1,300** | 40 / 20 / 30 / 10 | **1,400** | +∞ / +∞ | 0.36 – 1.28 | **$0.27 – $0.95** | Cụm phiên bản 3.0 từ Social Ads. |
| 8 | `adams time chart 2.0` | **720** | 20 / 10 / 10 / 20 | **780** | +85% / +∞ | 0.32 – 0.68 | **$0.24 – $0.51** | Cụm phiên bản 2.0. |
| 9 | `adams timeline` | **590** | 50 / 30 / 40 / 10 | **720** | +823% / +1,312% | 0.33 – 0.75 | **$0.25 – $0.56** | — |
| 10 | `adams chronological chart` | **320** | 30 / 20 / 20 / 10 | **400** | +324% / +555% | 0.31 – 0.86 | **$0.23 – $0.64** | — |
| 11 | `adams timeline chart` / `adams time chart book` | **260** / **210** | 20 / 10 / 20–40 / 10–40 | **320** (mỗi từ) | +614% ~ +2,100% | 0.30 – 0.83 | **$0.22 – $0.62** | Ý định mua sách rất cao. |
| 12 | 17 từ long-tail Adams khác (`adams bible timeline`, `adams bible timeline chart`, `adams history chart`, `adams map of history reviews`, `adams synchronological chart of history`, `adams bible chart`, `adams time chart 3.0 review`, `adams map of history book`, `adams chronological chart of history`, `sebastian adams synchronological chart`, `adams book of history`, `the adams time chart`, `adams synchronological chart of universal history`, `adams synchronological map of history`, `sebastian adams chart`, `adams time chart christian gift`, `sebastian adams chart of history`, `adams time chart gifts`, `sebastian c adams chronological chart`, `adams time chart hardcover`, `buy adams time chart`) | **10 – 140** | 0–10 / nước | **20 – 180** | +250% ~ +1,900% | 0.28 – 1.63 | **$0.21 – $1.21** | Đã đồng bộ đủ 51 dòng `gkp_csv` vào `hunter_master.db`. |

> **Tổng hợp so sánh cầu tìm kiếm thật (đã khử trùng cụm Close Variants trên GKP `384-322-8893`):**
> - **Cụm Adams Map (Brand + PD 1871):** **`~18,400/tháng` tại Mỹ (`~22,450/tháng` trên 5 nước Tier-1)** — tăng trưởng `+514%` đến `+2,610%` trong 3 tháng! Top of Page Bid chỉ **`$0.22 – $0.95 USD`**.
> - **Cụm Bible Timeline (Ngách chung + `amazingbibletimeline.com`):** **`~6,800 – 7,800/tháng` tại Mỹ (`~8,200 – 9,500/tháng` trên 5 nước Tier-1)** — ổn định (`0%` 3M / `+23%` YoY), riêng tên brand `amazing bible timeline` chỉ đạt **`320/tháng`**, còn `amazing bible timeline chart` đạt **`210/tháng` US (`250` Tier-1)**.

---

#### 1C. Bảng riêng các dòng SỐ ƯỚC TÍNH THAM CHIẾU (`volume_source = 'estimated'` trong `hunter_master.db`)

Tuyệt đối **KHÔNG** dùng bảng dưới đây làm số liệu Keyword Planner thật. Bảng này liệt kê đúng các dòng hạt giống `estimated` đang lưu cho `id=12` (`amazingbibletimeline.com`) và `id=52` (`biblehistorychart.com`) để đối chiếu sai lệch:

| Candidate ID & Domain | Từ khoá trong bảng `keywords` | Volume `estimated` (DB) | CPC `estimated` (DB) | Đối chiếu số GKP THẬT (`384-322-8893`) | Kết luận kiểm toán |
|---|---|---:|---:|---|---|
| **ID 12** (`amazingbibletimeline.com`) | `bible timeline chart` | `9,900` | `$1.48` | **4,400 US / 5,400 Tier-1 · `$0.24–$0.72`** | DB `estimated` **thổi phồng 1.8x–2.25x Volume** & **2.05x CPC trần**. |
| **ID 12** (`amazingbibletimeline.com`) | `amazing bible timeline` | `6,600` | `$1.62` | **320 US / 320 Tier-1 · `$0.62–$1.93`** | DB `estimated` **thổi phồng 20.6 lần Volume**! Cầu Brand của site này thực tế rất nhỏ. |
| **ID 12** (`amazingbibletimeline.com`) | `world and bible history wall chart` | `3,500` | `$1.40` | *Chưa đo trực tiếp* (từ gần nhất `bible and world history timeline chart` chỉ có **30 US / 40 Tier-1**) | Nhiều khả năng thực tế `< 100/tháng` — cần xuất CSV GKP kiểm tra lại. |
| **ID 12** (`amazingbibletimeline.com`) | `biblical genealogy poster` | `2,400` | `$1.55` | *Chưa đo trực tiếp trong `384-322-8893`* | Cần check thẳng trên Google Keyword Planner Chrome. |
| **ID 52** (`biblehistorychart.com`) | `bible history chart` | `8,100` | `$1.45` | *Chưa đo trực tiếp* (từ gần nhất `bible history timeline chart` = **170 US / 210 Tier-1**, `chart of biblical history` = **70 US / 90 Tier-1**) | **Cảnh báo rủi ro cao:** Rất có thể Volume thật của `bible history chart` chỉ từ `100 – 500/tháng`, KHÔNG phải `8,100`! Bắt buộc kiểm tra trên Keyword Planner trước khi đầu tư. |
| **ID 52** (`biblehistorychart.com`) | `bible timeline wall chart` | `6,600` | `$1.52` | **30 US / 40 Tier-1 · `$0.31–$0.53`** | DB `estimated` **thổi phồng 165–220 lần Volume**! |
| **ID 52** (`biblehistorychart.com`) | `world and bible history timeline poster` | `4,800` | `$1.46` | *Chưa đo trực tiếp* (gần nhất `world history timeline wall chart` = **10 US / 20 Tier-1**) | Cần check trực tiếp trên Keyword Planner Chrome. |

---

## PHẦN B — XẾP HẠNG THỨ TỰ TIỀM NĂNG & ƯU TIÊN CHẠY TRƯỚC CHO 16 SẢN PHẨM KHÔNG BẢN QUYỀN

### B.1. Hệ Thống Chấm Điểm 5 Tiêu Chí Thực Chiến (Thang 100 điểm)

Toàn bộ 16 sản phẩm không bản quyền (tương ứng danh sách 16 sản phẩm Nhóm A Public Domain `<1931`, Nhóm B PDF Kiến thức Công cộng `$0` Cost, và Nhóm C Biểu đồ Dữ liệu Công cộng trích từ [hunter_master.db](file:///d:/3.%20Drop/dropship-ads-hunter/data/hunter_master.db)) được chấm điểm minh bạch trên 5 trục:

1. **Sạch bản quyền & An toàn tài khoản Google Ads (`25đ`):**
   - `23–25đ`: Tác phẩm gốc Public Domain `<1931` hoặc cụm từ khoá kỹ thuật/biểu đồ generic 100% không chạm Trademark của bất kỳ đối thủ nào.
   - `17–21đ`: An toàn pháp lý khi tự biên soạn/dùng bản PD thay thế, nhưng không được chạy tên thương hiệu đối thủ đương đại hoặc phải né từ ngữ nhạy cảm (chữa bệnh/tâm thần) trên Google Ads.
2. **Volume thực & CPC rẻ (`20đ`):**
   - Dựa trên mức đã kiểm chứng GKP (`gkp_csv`) hoặc độ mạnh từ khoá ý định mua (`pdf`, `blueprint`, `plans`, `chart`, `workbook`) + mức CPC ước tính (`$0.53–$1.72`). *Lưu ý: 15/16 kèo chưa có CSV GKP thật từ `384-322-8893` đều bị giữ trần điểm thận trọng ở mục này.*
3. **Độ hở Google Search / Shopping (`20đ`):**
   - `18–20đ`: Đối thủ đang `0 mẫu Search Live` / bỏ trống hoàn toàn Shopping (`campervanwiringdiagram.com`, `mosermakes.com`, `kjv1611.org`, `shop.thebudgetmom.com`, `navarrotherapy.com`).
   - `10–15đ`: Đã có `1–12+` mẫu Ads nhưng còn ngách/định dạng số chưa khai thác.
4. **Biên lợi nhuận & Khả năng đạt AOV ≥ $50 (`20đ`):**
   - `18–20đ`: `COGS $0.00` (100% PDF số, Break-even ROAS `~1.07x`) hoặc vật lý COGS `$6.0–$7.5` bán kèm Bundle + Order Bump số đạt AOV `$50–$74`.
5. **Tốc độ ra camp test được ngay (`15đ`):**
   - `13–15đ`: Đã có sẵn Landing Page HTML trong `generated_sites/` hoặc làm xong PDF/Spreadsheet trong 1–3 ngày là lên camp ngay.
   - `5–9đ`: Phải tự vẽ lại đồ hoạ phức tạp + test xưởng in khổ lớn/cán màng + ống cuộn trước khi bán.

---

### B.2. Bảng Tổng Hợp Xếp Hạng #1 Đến #16 & Chia 3 Đợt Triển Khai

| Hạng | Đợt | Tên sản phẩm không bản quyền (ID trong DB) | Nhóm pháp lý & Giá vốn | Giá bán & Target AOV | Volume & CPC *(Ghi rõ nguồn)* | Độ hở Google Ads (`hunter_master.db`) | C1: An toàn (`25`) | C2: Vol/CPC (`20`) | C3: Độ hở (`20`) | C4: Biên/AOV (`20`) | C5: Tốc độ (`15`) | **Tổng (/100)** |
|---:|:---:|---|---|---|---|---|---:|---:|---:|---:|---:|---:|
| **#1** | **Đợt 1** | **Adams Synchronological Chart 1871** (`id=1`, `id=53`) | PD `<1931` (`1871`) · PDF `$0` / In `$6.0–$6.8` | `$39.99 – $179.97` · AOV **`$50–$72`** | **GKP THẬT:** `~18.4K` US / `~22.5K` T1 unique · CPC **`$0.22–$0.95`** | `adamsmapofhistory.com` chỉ 3 Search Ads; đối thủ FB/AppLovin bơm cầu sẵn | 25 | 20 | 14 | 20 | 15 | **94** |
| **#2** | **Đợt 1** | **Clarence Larkin — 42 Biểu Đồ Tiên Tri (1918)** (`id=2`, `id=14`) | PD `<1931` (`1918`) · PDF/Vector `$0` (In `$7.5`) | `$39.99 – $65.99` · AOV **`$56–$62`** | *Ước tính:* `31,600` · CPC `$0.95–$1.25` *(Chờ check GKP)* | **`0` mẫu Search Live** (`kjv1611.org`) · `clarencelarkinbooks` bỏ trống Search | 25 | 14 | 18 | 18 | 14 | **89** |
| **#3** | **Đợt 1** | **Sơ đồ Mạch điện 12V & Solar Campervan** (`id=8`, `id=59`) | Tự vẽ kỹ thuật · **100% PDF `$0`** | `$39.00 – $89.00` · AOV **`$55`** | *Ước tính:* `24.6K–35.3K` · CPC `$1.15–$1.30` *(Chờ GKP)* | **`0` mẫu Search & `0` Shopping Live** ở cả 2 domain tham chiếu | 23 | 14 | 20 | 19 | 11 | **87** |
| **#4** | **Đợt 1** | **Kho Bản vẽ Mộc, Nhà kho & Chuồng gà Walk-in** (`id=3, 18, 45, 60`) | Kỹ thuật + PD `<1930` · **100% PDF `$0`** | `$37.00 – $129.00` · AOV **`$56–$74`** | *Ước tính:* `42K–121K` · CPC `$1.05–$1.35` *(Chờ GKP)* | `rogueengineer` chỉ 1 mẫu; bỏ trống nhánh long-tail `walk in chicken coop plans pdf` | 21 | 15 | 16 | 20 | 12 | **84** |
| **#5** | **Đợt 2** | **Sổ tay Quản lý Ngân sách Gia đình & Chia lương** (`id=19`) | Tự thiết kế bảng biểu · **100% PDF `$0`** | `$48.00 – $89.00` · AOV **`$56`** | *Ước tính:* `33,400` · CPC `$1.15–$1.28` *(Chờ GKP)* | **`0` mẫu Search & `0` Shopping Live** (`shop.thebudgetmom.com`) | 20 | 13 | 19 | 18 | 11 | **81** |
| **#6** | **Đợt 2** | **Bộ Sổ tay CBT, Gắn bó Lo âu & Ranh giới** (`id=4, 65, 66`) | Khung CBT tự soạn · **100% PDF `$0`** | `$39.00 – $89.00` · AOV **`$50–$56`** | *Ước tính:* `24.8K–54.9K` · CPC `$1.28–$1.50` *(Chờ GKP)* | `navarrotherapy.com` **`0` mẫu Search/Shopping**; `attachmentproject` 2 mẫu | 18 | 13 | 18 | 19 | 12 | **80** |
| **#7** | **Đợt 2** | **The Kybalion (1908) & Art of Worldly Wisdom (1892)** (`id=9`) | PD `<1931` (`1908/1892`) · **100% PDF `$0`** | `$47.00 – $72.75` · AOV **`$52`** | *Ước tính:* `86,700` · CPC `$0.92–$1.22` *(Chờ GKP)* | `stantaylor.com` có 11 Search Live; chỉ an toàn nếu bid trực tiếp tên sách PD | 20 | 14 | 13 | 18 | 13 | **78** |
| **#8** | **Đợt 2** | **Giáo trình PDF + Thẻ bài Huấn luyện Chó Cưng** (`id=43`) | Tự biên soạn · **100% PDF `$0`** | `$47.00 – $67.00` · AOV **`$54`** | *Ước tính:* `48,500` · CPC `$1.48–$1.62` *(Chờ GKP)* | ClickBank/affiliate cạnh tranh trung bình–cao; CPC hơi cao hơn nhóm DIY | 21 | 12 | 13 | 18 | 11 | **75** |
| **#9** | **Đợt 2** | **McGuffey Readers (1836) & Phonics Tập đọc Trẻ nhỏ** (`id=44, 58`) | PD `<1931` + tự soạn · **100% PDF `$0`** | `$37.00 – $129.00` · AOV **`$64–$89`** | *Ước tính:* `28.4K–31K` · CPC `$1.40–$1.72` *(Chờ GKP)* | Phải tránh từ khoá brand sống (`Reading Head Start`); đánh cụm generic Phonics | 19 | 11 | 14 | 19 | 10 | **73** |
| **#10** | **Đợt 2** | **Uriah Smith *Daniel & Revelation* (1907) & Newton (1922)** (`id=24, 28`) | PD `<1931` · **PDF `$0`** / In `$6.5` | `$39.99 – $64.99` · AOV **`$52`** | *Ước tính:* `1,000` (tối thiểu IA) · CPC `$1.10` *(Chờ GKP)* | Chưa có DTC độc chiếm; thích hợp làm Upsell kẹp vào #2 (*Clarence Larkin*) | 25 | 8 | 17 | 13 | 8 | **71** |
| **#11** | **Đợt 3** | **Biểu đồ Lịch sử Kinh Thánh 6,000 Năm** (`id=52, 12` — *2 site Anh hỏi*) | Niên biểu Ussher 1650 PD (**Phải vẽ layout mới**) · In `$6.2` | `$39.95 – $89.99` · AOV **`$54–$58`** | **GKP THẬT:** cụm `bible timeline chart` `4.4K` US / `5.4K` T1 (`$0.24–$0.72`); `amazing bible timeline` chỉ **`320`** | LuckyBert LLC chạy **12 mẫu Search + Shopping + Video**; Master Books & Rose rất dày | 21 | 13 | 10 | 17 | 9 | **70** |
| **#12** | **Đợt 3** | **Culpeper Herbal (1814) & Thảo dược Bắc Mỹ (1919)** (`id=5, 36`) | PD `<1931` (`1814/1919`) · In `$5.8` + PDF | `$34.99 – $74.00` · AOV **`$49–$50`** | *Ước tính:* `29K–36.8K` · CPC `$1.08–$1.22` *(Chờ GKP)* | Bỏ trống mảng Poster nhưng vướng kiểm duyệt gắt *Health/Medical Claims* trên Google Ads | 17 | 13 | 15 | 16 | 7 | **68** |
| **#13** | **Đợt 3** | **Biểu đồ Nhạc lý Guitar & Vòng Bậc 5** (`id=56`) | Kiến thức chung (**Phải dàn trang mới**) · In `$6.0` | `$39.99 – $89.99` · AOV **`$56`** | *Ước tính:* `31,500` · CPC `$1.15–$1.20` *(Chờ GKP)* | Amazon bán poster nhạc lý `$14–$19` rất nhiều; phải kèm Desk Mat/PDF mới giữ được AOV `$56` | 24 | 12 | 12 | 12 | 6 | **66** |
| **#14** | **Đợt 3** | **Biểu đồ Giải phẫu Cơ thể, Thần kinh & Huyệt đạo** (`id=6, 54`) | *Gray's Anatomy* 1858 PD + tự vẽ · In `$5.5–$6.5` | `$38.99 – $79.99` · AOV **`$52–$55`** | *Ước tính:* `14.2K–41.5K` · CPC `$1.05–$1.35` *(Chờ GKP)* | `acupunctureproducts` có 6 mẫu Shopping + 1 Search; in khổ thật (`Life-Sized`) tốn công đóng gói | 23 | 12 | 11 | 12 | 6 | **64** |
| **#15** | **Đợt 3** | **Le Guide Culinaire (1907) — Escoffier's 5 Mother Sauces** (`id=10`) | PD `<1931` (`1907`) · In `$5.5` + PDF | `$34.99 – $54.99` · AOV **`$48`** | *Ước tính:* `29,400` · CPC `$1.20–$1.45` *(Chờ GKP)* | Bỏ trống Chart/PDF nhưng tệp mua sách Escoffier thiên về sách giấy sưu tầm, khó đẩy AOV `$50+` bằng PDF | 24 | 11 | 14 | 8 | 5 | **62** |
| **#16** | **Đợt 3** | **Bảng Tuần hoàn Nguyên tố Hoá học Minh hoạ** (`id=55`) | Dữ liệu IUPAC công cộng (**Phải vẽ 118 ô mới**) · In `$6.5` | `$45.00 – $95.00` · AOV **`$58`** | *Ước tính:* `22,000` · CPC `$1.22–$1.29` *(Chờ GKP)* | Amazon tràn ngập bảng tuần hoàn `$8–$15`; giá trị của `titan-maps.com` nằm ở công vẽ 118 hình minh hoạ thủ công | 24 | 11 | 11 | 8 | 5 | **59** |

> **Ghi chú mở rộng ngoài danh sách 16:** Trong `hunter_master.db` còn kèo **`The Histomap: 4,000 Years of World Power Timeline` (`id=7`, John B. Sparks, xuất bản 1931)** cực kỳ sát DNA Adams Map (`win_score 91`, `total_volume estimated 26,300`). Tuy nhiên ở thời điểm hiện tại (`01/12/2026`), bản năm 1931 **chỉ chính thức hết hạn bản quyền tại Mỹ vào ngày `01/01/2027`** (còn đúng 31 ngày nữa). Anh Dũng iu có thể chuẩn bị sẵn file in & landing page trong tháng 12 để mở camp đúng `01/01/2027`!

---

### B.3. Chi Tiết Chiến Thuật 3 Đợt Triển Khai

#### ĐỢT 1 — Chạy test ngay tuần đầu (`#1` đến `#4`): Nhanh nhất, an toàn nhất, có đòn bẩy sẵn
1. **#1 · Adams Synchronological Chart 1871 (`94/100`)** — *Ưu tiên số 1 tuyệt đối*:
   - **Vì sao chạy đầu:** Đây là kèo **DUY NHẤT** đã có số GKP thật từ `384-322-8893` (`~18.4K` unique US / `~22.5K` unique Tier-1, CPC thật chỉ `$0.22–$0.95 USD`), đã có sẵn giao diện Local tại [index.html](file:///d:/3.%20Drop/dropship-ads-hunter/generated_sites/adams-map-of-history/index.html), sẵn bộ Ads Editor CSV ([adamshistory_3843228893_gads_editor_v2.csv](file:///d:/3.%20Drop/dropship-ads-hunter/exports/adamshistory_3843228893_gads_editor_v2.csv)) và đã chứng minh ra đơn thật trên Shopify `adamshistory.us` (`48` đơn trong analytics, AOV `$58.50–$72.13`).
   - **Cách làm chuẩn:** Bổ sung ngay SKU **file scan phục chế 600DPI Printable PDF (`$29.99–$39.99`)** + **Order Bump `The Chart Key + 10-Lesson Study Guide PDF` (`$9.99–$14.99`, `$0` cost)** vào phễu hiện tại để ăn cả khách mua bản số tức thì lẫn khách mua bản in.
2. **#2 · Clarence Larkin *Dispensational Truth* 1918 (`89/100`)** — *Kèo PD song sinh ngon nhất*:
   - **Vì sao chạy ngay tuần 1:** Xuất bản `1918` (tác giả mất `1924`) → **100% Public Domain**, chạy thẳng tên `[dispensational truth]` và `[clarence larkin charts]` cực kỳ an toàn cho tài khoản Google Ads; đối thủ đang bỏ trống Search; và **đã có sẵn giao diện mẫu** tại [index.html](file:///d:/3.%20Drop/dropship-ads-hunter/generated_sites/clarence-larkin-prophecy-charts/index.html).
   - **Cách đánh:** Đóng gói **42 biểu đồ tiên tri 600DPI Vector/PDF + Ebook giải nghĩa gốc 1918** (`$39.99` tiêu chuẩn · `$54.99` Collector Pack · `$65.99` Church/Study License), cost `$0.00`. *Hành động trước khi scale:* Thả `dispensational truth` & `clarence larkin charts` vào Keyword Planner `384-322-8893` xuất CSV để kiểm chứng Volume thật (hiện DB đang là `estimated 31,600`).
3. **#3 · Sơ đồ Mạch điện 12V & Điện Mặt trời Xe Campervan (`87/100`)** — *Kèo PDF `$0` Cost bỏ trống Search 100%*:
   - **Vì sao chạy ngay tuần 1:** Cả `campervanwiringdiagram.com` lẫn `mosermakes.com` đều đang **`0` mẫu Google Search & Shopping Live**. Người tự độ xe van tại Mỹ bỏ ra `$3,000–$10,000` mua pin Lithium & bộ kích điện Victron nên rất sợ đấu sai gây cháy xe → sẵn sàng chi `$39–$79` mua bộ sơ đồ PDF chuẩn xác (`campervan electrical wiring diagram pdf`, `12v van solar wiring blueprint pdf`). Không dính bất kỳ bản quyền/thương hiệu nào.
4. **#4 · Kho Bản vẽ Mộc, Nhà kho Sân vườn & Chuồng gà Walk-in (`84/100`)** — *Kèo PDF `$0` Cost bền vững quanh năm*:
   - **Vì sao chạy tuần 1:** Chỉ cần tách hẳn tên thương hiệu sống (`teds woodworking`, `myshedplans`), chỉ đánh vào từ khoá quy cách kỹ thuật + đuôi `pdf`/`plans`/`blueprints` (`walk in chicken coop plans pdf`, `backyard shed plans pdf`, `diy furniture build plans pdf`). Dễ bán gói Bundle `$49–$97` (`COGS $0`) kèm bảng tính vật tư (Cut List & Shopping List).

#### ĐỢT 2 — Mở rộng PDF `$0` Cost (`#5` đến `#10`): Biên lãi ~93.5%, không áp lực ship
- **#5 Ngân sách Gia đình (`81đ`)** & **#6 Sổ tay CBT (`80đ`)**: Lên camp tiếp theo ngay sau khi kiểm tra GKP CSV cho nhóm từ khoá generic (`printable family budget binder pdf`, `anxious attachment workbook pdf`). Lưu ý với #6 tuyệt đối không dùng cam kết y tế/điều trị bệnh trên Landing Page & Ads.
- **#7 *The Kybalion* (1908) & *Art of Worldly Wisdom* (`78đ`)**: Chỉ bid trực tiếp cụm Public Domain (`[the kybalion]`, `[the art of worldly wisdom]`), **tránh** chạy từ khoá brand đương đại như `stan taylor` hay `black book of power` để tránh lỗi Trademark & Misrepresentation.
- **#8 Huấn luyện Chó (`75đ`)** & **#9 McGuffey Phonics (`73đ`)**: Dùng để đa dạng hoá ngách sang thú cưng và phụ huynh khi tài khoản Ads đã ổn định ngân sách.
- **#10 Uriah Smith (1907) & Isaac Newton (1922) (`71đ`)**: Gom làm **Upsell/Order Bump `$14.99–$24.99`** ngay trong phễu #2 (*Clarence Larkin*) vì cùng tệp khách nghiên cứu Kinh Thánh & sách Khải Huyền.

#### ĐỢT 3 — Cần đầu tư làm sản phẩm in / thiết kế đồ hoạ lại từ đầu (`#11` đến `#16`)
- **#11 · Biểu đồ Lịch sử Kinh Thánh 6,000 Năm (`biblehistorychart.com` / `amazingbibletimeline.com` — `70/100`)**:
  - **Không nên chọn làm kèo mở màn độc lập**, vì: (a) đồ hoạ hiện đại của 2 web kia **còn bản quyền**, phải tự vẽ lại từ dữ liệu niên biểu công cộng; (b) số GKP thật cho thấy từ khoá brand `amazing bible timeline` chỉ đạt **`320/tháng`**, còn cụm chung `bible timeline chart` (`4,400 US / 5,400 Tier-1`) đã có LuckyBert LLC (`12` mẫu Live), Master Books (`40+` mẫu), Rose Publishing cạnh tranh trực tiếp; (c) sản phẩm in cán màng `37x45` / `45x37` đóng ống cuộn chịu phí ship và rủi ro móp ống.
  - **Cách khai thác thông minh nhất:** Nếu muốn ăn tệp `bible timeline chart` (`$0.24–$0.72 USD` theo GKP thật!), hãy dùng **chính kèo #1 (`Adams Synchronological Chart 1871` — vốn đã tích hợp sẵn 6,000 năm Kinh Thánh & Lịch sử Thế giới và đã sẵn sàng bán ở `adamshistory.us`)** làm **Campaign 2 (`AG3_Bible_World_History_Chart`)** như đã thiết kế sẵn trong `gads_top1_engine.py`, thay vì tốn công thiết kế và in thêm 1 mã poster tròn mới hoàn toàn từ số 0!
- **#12 đến #16 (Thảo dược, Nhạc lý, Giải phẫu, Escoffier, Bảng tuần hoàn):** Đều là ý tưởng tốt về mặt pháp lý, nhưng chỉ nên triển khai ở Đợt 3 khi đã chuẩn hoá xong đội thiết kế đồ hoạ 300–600DPI và đối tác in ấn cán màng/đóng gói ống cuộn tại Mỹ hoặc Trung Quốc (Printful/Gelato/xưởng riêng).

---

## HÀNH ĐỘNG ĐỀ XUẤT NGAY TIẾP THEO ĐỂ HOÀN THIỆN SỐ GKP 100%

Hiện trong `hunter_master.db` mới chỉ có **`1/78` sản phẩm** (`id=1` Adams Map) có dữ liệu Keyword Planner thật. Để trước khi xuống tiền chạy Đợt 1 (`#2`, `#3`, `#4`) và thẩm định nốt phần còn thiếu của `biblehistorychart.com`:
1. Anh Dũng iu mở Chrome đã đăng nhập sẵn tài khoản **`384-322-8893`** → vào **Keyword Planner → Get search volume and forecasts**, dán đúng danh sách 15 cụm từ khoá hạt giống sau (chọn vùng **United States**, hoặc thêm **CA/UK/AU**):
   - Nhóm Đợt 1: `dispensational truth`, `clarence larkin charts`, `campervan electrical wiring diagram pdf`, `12v van solar wiring diagram`, `chicken coop plans pdf`, `backyard shed plans pdf`, `diy furniture build plans pdf`
   - Nhóm kiểm chứng bổ sung 2 site Bible: `bible history chart`, `biblehistorychart`, `world and bible history wall chart`, `biblical genealogy poster`
   - Nhóm Đợt 2 mở rộng: `budget by paycheck workbook`, `anxious attachment workbook`, `the kybalion book`, `cbt therapy workbook pdf`
2. Tải file CSV từ Keyword Planner thả vào `d:\3. Drop\dropship-ads-hunter\data\gkp_inbox\` → bấm **Quét thư mục gkp_inbox** trên giao diện `http://127.0.0.1:8765/` để toàn bộ DB cập nhật sang badge **`GKP Thật`** trước khi mở ví chạy Ads!
