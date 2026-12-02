# Biên Bản Giám Sát & Đối Chiếu QA Chéo (Worker 6 Watchdog) — `forgottenapothecarybook.com`

- **Vai trò:** Worker 6 (`Continuous QA Monitor Watchdog`) — Phiên điều phối 7 Agent (`squad-7-agent-template.md`)
- **Mục tiêu kiểm toán:** `https://www.forgottenapothecarybook.com/` (đối chiếu chéo W1–W5 & `data/hunter_master.db`)
- **Thời điểm chốt sổ QA:** `2026-12-02 00:43` (`UTC+7`)

---

## 1. Trạng Thái Giám Sát 5 Worker (Health, Runtime & Coverage)

| Worker | Vai trò & File đầu ra | Trạng thái lúc chốt sổ | Sự cố kỹ thuật / Blocker | Đánh giá hoàn thành nhiệm vụ |
|---|---|---|---|---|
| **W1** (`afc83c5f`) | Product Funnel, Owner & Copyright — [w1_product_copyright.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w1_product_copyright.md) (`29,777 B`) | **DONE** (đã `send_message` lúc `00:42:18`) | 1 lỗi `search_web` thoáng qua ở step 4, tự phục hồi ngay | **100% Đạt** — Truy xuất full `/index.js`, cây OTO 4 tầng, RDAP, USCO/USPTO/CBP & Archive.org API |
| **W2** (`f5a3d351`) | Browser Live (Site, Meta Ads, Google Ads Transparency, US GKP) — Transcript & snapshots | **ĐANG CHẠY** (Step 196, >8 phút; **chưa gửi `send_message`**) | 1 lỗi timeout permission `evaluate_script` (60s) ở step 9, đã chuyển sang snapshot DOM; không gặp CAPTCHA/429 | **Đã thu đủ dữ liệu cốt lõi (~95%)** — Đã lấy xong site live, Meta Ad Library, Google Ads Transparency (`AR09092908660027293697`), và bảng **8 từ khóa GKP US (`Hoa Kỳ`)** (`L148–L158`). Hiện đang kẹt vòng lặp chỉnh Location/Language trên tab **GKP Keyword Ideas** (`L160–L196`) |
| **W3** (`5ddea768`) | Google Ads / GMC Policy & SERP Competitors — [w3_google_ads_policy.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w3_google_ads_policy.md) (`24,858 B`) | **DONE** (đã `send_message` lúc `00:38:31`) | Không | **100% Đạt** — Có đối chiếu trực tiếp landing/checkout & tài liệu chính sách Google |
| **W4** (`f66cf27f`) | Unit Economics, Spend/Revenue & Strategic Pivot — [w4_economics_strategy.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w4_economics_strategy.md) (`25,410 B`) | **DONE** (đã `send_message` lúc `00:38:07`) | Không | **100% Đạt** — Mô hình hóa P&L Search/Shopping vs `#1 Adams`, `#13 Guitar`, `#15 Escoffier`, `#16 Periodic Table` |
| **W5** (`8e44c3fd`) | Tool Schema, DB & TrendTrack Integration — [w5_tool_integration_spec.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w5_tool_integration_spec.md) (`24,636 B`) | **DONE** (đã `send_message` lúc `00:37:21`) | Không | **100% Đạt** — Đọc `hunter_master.db` + 6 bug kỹ thuật kèm dòng code chính xác |

> **Cảnh báo điều phối cho AI Lead:** W2 Browser đã lấy đủ số liệu sống quan trọng nhất (Meta Ad Library + Google Ads Transparency + 8 từ khóa Historical US GKP), nhưng đang tốn thêm lượt ở tab GKP *Keyword Ideas* để đổi bộ lọc `Hong Kong`/`Tiếng Anh`. AI Lead có thể nhắn W2 chốt báo cáo ngay với dữ liệu đã thu thập (tránh chờ kéo dài).

---

## 2. Bảng Đối Chiếu Chéo Số Liệu & Phát Hiện Mâu Thuẫn (W1 – W5 vs `hunter_master.db`)

### 2.1. Pháp Nhân Sở Hữu, Hạ Tầng & Nền Tảng Kỹ Thuật

| Hạng mục | W1 | W2 (Live) | W3 | W4 | Phán quyết QA chuẩn hóa |
|---|---|---|---|---|---|
| **Chủ sở hữu** | **GLOBAL BROTHER SRL** (Bucharest, Romania) | **SC GLOBAL BROTHER SRL** (`AR09092908660027293697`) | **GLOBAL BROTHER SRL** (Romania) | **Global Brother SRL** | **KHỚP 100%** |
| **Nền tảng phễu** | **Checkout Champ WebBuilder v2** (`whitelabelId=10`, `campaign=121`) | CheckoutChamp (`cc_custom_*`) | **Ghi "Funnelish + CheckoutChamp"** *(nhầm do `fk-meta`)* | — | **MÂU THUẪN W1 vs W3** $\rightarrow$ Chuẩn là **Checkout Champ WebBuilder v2** (không phải Funnelish, không phải Shopify) |
| **Ngày đăng ký domain** | **`2026-02-26T12:27:37Z`** (RDAP) | — | — | Ghi **"đăng ký giữa 2026"** *(mid-2026)* | **CHỈNH XÁC SUẤT** $\rightarrow$ Chính xác là **26/02/2026** (cuối tháng 2/2026, ~9 tháng tuổi) |
| **Meta Pixel / GTM** | `725826429670873` / `GTM-WP3LJ2RN` | — | `725826429670873` / `GTM-WP3LJ2RN` | — | **KHỚP 100%** (trùng hệt `forgottenhomeapothecary.com`) |

### 2.2. Giá Bán, Ship, Order Bump & Phễu Upsell

| Hạng mục | W1 (Live `/checkoutsup` & `/index.js`) | W3 | W4 | DB `id=15` (`forgottenhomeapothecary.com`) | Phán quyết QA chuẩn hóa |
|---|---|---|---|---|---|
| **1 cuốn (`457`)** | **`$37.00` + `$9.99` ship = `$46.99`** (gạch `$173`) | `$37.00` (gạch `$173`) | `$37.00 + $9.99` = `$46.99` | `sale_price = 37.0` (`+$9.90` ship) | **KHỚP** (`$37.00 + $9.99` trên `forgottenapothecarybook.com`; `$9.90` là giá cũ trên `forgottenhomeapothecary.com`) |
| **2 cuốn (`471`) / 3 cuốn (`473`)** | **`$68.54`** / **`$88.23`** (Free Ship) | **`$68.54`** / **`$88.23`** (Free Ship) | — | `max_bundle_price = $97.00` | **CHÚ Ý CHÊNH LỆCH DB** $\rightarrow$ Gói 3 cuốn live trên `forgottenapothecarybook.com` là **`$88.23`** (không phải `$97.00`) |
| **Order Bump & OTO** | **Không có Order Bump trước thanh toán**; có **4 OTO + Downsell**: OTO1 **`$79`** $\rightarrow$ OTO2 **`$39`** $\rightarrow$ OTO3A **`$68`** / 3B **`$49`** $\rightarrow$ OTO4 **`$57` năm đầu (`$96/năm` gia hạn)** $\rightarrow$ Downsell **`$29`** | Nói chung về 4 free bonuses | Giả định mẫu chung: Order Bump `$9–$19`, OTO1 `$47–$67`, OTO2 `$27–$37/tháng` | — | **MÂU THUẪN MÔ HÌNH W1 vs W4** $\rightarrow$ W4 ước lượng theo mẫu ClickBank chung; dữ liệu thực tế từ `index.js` của W1 là **0 Order Bump + 4 OTO giá `$79 / $39 / $68-$49 / $57→$96/năm` + Downsell `$29`** |

### 2.3. Số Lượng Quảng Cáo Meta & Google Ads Transparency (LỆCH LỚN SO VỚI DB `id=15`)

| Kênh quảng cáo | W2 Live Browser (Observed) | DB `id=15` (`forgottenhomeapothecary.com`) | W5 Spec (`w5_tool_integration_spec.md`) | Phán quyết QA chuẩn hóa |
|---|---|---|---|---|
| **Meta Ad Library** | • `forgottenapothecarybook.com` (US active): **`~190`**<br>• `forgottenapothecarybook.com` (ALL active): **`~200`**<br>• `forgottenapothecarybook.com` (ALL active+inactive): **`~4,500`**<br>• `"Forgotten Home Apothecary"` (US active): **`~190`**<br>• `forgottenhomeapothecary.com` (active): **`0`** | `"Ngách chạy FB Video Ads cực mạnh tại Mỹ"` | Dùng `fb_brand_query` | **KHỚP XU HƯỚNG** — Toàn bộ Meta Ads hiện dồn traffic về `forgottenapothecarybook.com` (`~190` mẫu US đang chạy, lịch sử `~4,500` mẫu) |
| **Google Ads Transparency (`AR09092908660027293697`)** | • `forgottenapothecarybook.com`: **`42 ads` (US)** / **`53 ads` (Anywhere)**<br>• `forgottenhomeapothecary.com`: **`35 ads` (US)** | `gads_ar_id = ""`, `google_search_ads = "Thưa trên Search"` | Lo ngại `trendtrack_engine.py` bịa `33 ads` nếu `gads_live_count == 0`; đề xuất `"0 mẫu Live"` làm ví dụ | **SAI LỆCH NGHIÊM TRỌNG TRONG DB `id=15`!** Thực tế **Global Brother SRL (`AR09092908660027293697`) đang chạy `42` Google Ads US cho `forgottenapothecarybook.com` và `35` Google Ads US cho `forgottenhomeapothecary.com`** (`77` ads US cộng gộp). Tuyệt đối không ghi `"Bỏ trống Search"`! |

### 2.4. Google Keyword Planner (US `Hoa Kỳ`) — Vạch Trần Độ Phồng DB `estimated`

Dữ liệu thật từ tài khoản Google Ads `352-044-5342` (W2 chụp từ bảng Historical Metrics `Hoa Kỳ`, L148–L158):

| Từ khóa (US) | GKP Thật / tháng (W2) | Biến động 3T / YoY | Cạnh tranh | Giá thầu đầu trang (Thấp – Cao) | DB `id=15` (`estimated`) | Độ sai lệch DB |
|---|---:|---|---|---:|---:|---|
| `forgotten home apothecary` | **14,800** | -33% / **-80%** | Cao | `$0.26 – $1.82` | `33,100` (`$1.25`) | **Phồng 2.24x** |
| `apothecary book` | **8,100** | +23% / -33% | Cao | `$0.21 – $0.98` | — | — |
| `forgotten home apothecary book` | **5,400** | -16% / -76% | Cao | `$0.22 – $1.29` | — | — |
| `herbal remedies book` | **5,400** | 0% / -33% | Cao | `$0.22 – $2.45` | `22,200` (`$1.35`) | **Phồng 4.11x** |
| `medicinal herbs book` | **5,400** | 0% / -33% | Cao | `$0.22 – $2.45` | — | — |
| `the lost book of herbal remedies` | **2,900** | -46% / -64% | Cao | `$0.18 – $0.89` | — | — |
| `forgotten apothecary` | **880** | 0% / -64% | Cao | `$0.25 – $1.60` | — | *(<1.000: dễ bị `server.py` lọc mất!)* |
| `forgotten apothecary book` | **480** | 0% / +23% | Cao | `$0.23 – $1.26` | — | *(<1.000: dễ bị `server.py` lọc mất!)* |
| **Tổng 8 từ khóa GKP thật** | **43,360** | **Đang giảm mạnh YoY** | **Cao** | **`$0.18 – $2.45`** | **`92,000` (`$1.24`)** | **DB phồng >2.1x & che giấu xu hướng giảm `-33%` đến `-80%` YoY** |

- **Đối chiếu với W4 (Unit Economics):** Khung CPC thực tế `$0.18 – $2.45` (với generic `herbal remedies book` lên tới **`$2.45`** và brand `forgotten home apothecary` tới **`$1.82`**) **xác thực hoàn toàn giả định CPC `$0.80–$1.80` của W4** — thậm chí còn bất lợi hơn ở nhóm từ khóa generic (`$2.45`), củng cố thêm phán quyết **NO-GO** khi chạy Google Search trực diện.
- **Đối chiếu với W5 (`server.py` filter `< 1,000`):** Hai từ khóa chính xác tên domain mới (`forgotten apothecary = 880`, `forgotten apothecary book = 480`) đều **dưới `1,000`/tháng**, xác nhận 100% cảnh báo của W5 rằng mọi từ khóa GKP `< 1,000` bắt buộc phải gắn `"GKP"` trong `kw_type` nếu không sẽ bị `upsert_candidate` & `list_all_candidates` âm thầm loại bỏ!

### 2.5. Bản Quyền & Mốc Năm Public Domain (`<1931`)

| Hạng mục | W1 | W3 | W4 | W5 | Phán quyết QA chuẩn hóa |
|---|---|---|---|---|---|
| **Phân loại bản quyền** | `copyrighted_modern` (2024–2026) · Tác giả sống **Dr. Nicole Apelian** + **USPTO `#7,943,781`, `#8,065,574`** + **CBP `COP 25-00391`** + **USCO `TXu 2-445-163`...** | Hiện đại (ISBN `979-8988024095`...) | Hiện đại (2024–2026) | `copyrighted_modern` | **KHỚP 100%** |
| **`pub_year_num` trong DB `id=79`** | Xuất bản sách **10/2024**, Terms web **06/2026** | Terms **06/2026** | 2024–2026 | Đề xuất `2026` (theo web) | **CHUẨN HÓA CHO DB `id=79`**: Nên đặt **`pub_year_num = 2024`** (năm xuất bản sách gốc, khớp `id=15`) và ghi rõ `"2024 (Sách) / 2026 (Phễu web)"` trong `pub_year` |
| **Cảnh báo bẫy 1931** | *Maud Grieve (1931)* chỉ vào US PD từ **01/01/2027**; hiện dùng **<=1930** (*Culpeper 1813/1814*, *King's 1898/1905*, *Sturtevant 1919*) | Khớp cảnh báo **01/01/2027** cho Grieve 1931 | Khớp **<=1930** (*Culpeper*, *King's*, *Sturtevant*) | Khớp **<=1930** (*Culpeper*, *Wild Plants 1919*) | **KHỚP 100%** |

---

## 3. Khuyến Nghị Chốt Sổ Cho AI Lead (Sau QA Chéo)

1. **Xử lý W2 Browser:** Nhắc W2 dừng thử bộ lọc *Keyword Ideas* và gửi báo cáo ngay với bộ số liệu đã chụp được (`~190` Meta US / `~4,500` tổng Meta, `42`/`35` Google Ads US của `AR09092908660027293697`, và `8` từ khóa US GKP Historical).
2. **Hiệu chỉnh DB cho `id=79` (`forgottenapothecarybook.com`) và `id=15` (`forgottenhomeapothecary.com`):**
   - Nhập `id=79` tách biệt khỏi `id=15` (`priority_rank=99`, `launch_wave='Đợt 3'`, `is_starred=0`, `copyright_tier='copyrighted_modern'`, `pub_year_num=2024`).
   - Cập nhật ngay `gads_ar_id = 'AR09092908660027293697'`, `gads_advertiser = 'SC GLOBAL BROTHER SRL'`, `google_search_ads = '42 mẫu US Live (forgottenapothecarybook.com)'` (cho `id=79`) và `'35 mẫu US Live (forgottenhomeapothecary.com)'` (cho `id=15`), `max_bundle_price = 88.23` (cho `id=79`), `volume_source = 'gkp_csv'` với số GKP thật (gắn `"GKP"` trong `kw_type` cho 2 từ khóa `<1,000`).
3. **Phán quyết chiến lược thống nhất (W1+W3+W4):** **NO-GO tuyệt đối** với clone/chạy Google Ads cho `forgottenapothecarybook.com` (đụng IP Global Brother SRL, vi phạm 4 tầng chính sách Google Ads/GMC, âm kinh tế đơn vị trên Search `-$22.46` đến `-$28.71/đơn`). Giữ làm benchmark `Đợt 3`; chỉ pivot sang **Clean-Room Botanical Chart PD `<= 1930`** ở Đợt 3 sau khi kiểm GKP thật các cụm từ phi thương hiệu sạch bệnh lý.
