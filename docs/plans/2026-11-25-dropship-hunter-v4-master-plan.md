# Dropship Google Ads — Winner Hunter v4.0 Master Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use `subagent-driven-development` (recommended) or `executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Nâng cấp `d:\3. Drop\dropship-ads-hunter` thành phiên bản **v4.0** có kho dữ liệu hợp nhất (giữ 100% kèo cũ + mở rộng tối đa kèo mới chuẩn `adamsmapofhistory.com`), phân loại chính xác **Vật lý chủ lực vs Hybrid Vật lý+PDF vs 100% PDF số**, tích hợp **bộ não AI phân tích sâu 8 lớp & tự săn kèo**, và kết nối **Google Ads Keyword Planner hợp lệ (API chính chủ + Auto-CSV)**.

**Architecture:** Ứng dụng chạy cục bộ 100% bằng Python 3.11 stdlib (`ThreadingHTTPServer` + SQLite `data/hunter_master.db` + HTML/CSS/JS đơn tệp `static/index.html`), mở rộng theo mô-đun độc lập (`migrate_merge_dbs.py`, `harvester.py`, `adams_hunter.py`, `ai_brain.py`, `gads_keyword_client.py`) để mỗi phần có thể kiểm thử và chạy tách biệt mà không phụ thuộc thư viện bên ngoài.

**Tech Stack:** Python 3.11 stdlib (`sqlite3`, `http.server`, `urllib.request`, `json`, `csv`, `re`), SQLite 3, Vanilla JS/CSS (Swiss Minimalist Studio Shell), REST API chính chủ cho **Gemini API (Google Search Grounding)** / **Claude API (`claude-opus-5-5`)** / **OpenAI API** và **Google Ads API (`KeywordPlanIdeaService`)**.

**Spec References:**
- Thiết kế nền tảng & chấm điểm: [dropship_hunter_design_spec.md](file:///C:/Users/Admin/.gemini/antigravity/brain/75a85f02-5a39-4119-8f91-acee6b46497d/dropship_hunter_design_spec.md)
- Thiết kế giao diện Studio v3.0: [ui_redesign_spec_v3.md](file:///C:/Users/Admin/.gemini/antigravity/brain/75a85f02-5a39-4119-8f91-acee6b46497d/ui_redesign_spec_v3.md)

---

## Tổng Quan Dự Án & Chuẩn Mực Gốc (`adamsmapofhistory.com`)

### 1. Công Thức Kinh Doanh Thực Chiến Đã Kiểm Chứng
- **Mô hình:** Dropship từ Trung Quốc / in ấn theo đơn (POD/xưởng in nhẹ) sang thị trường Mỹ, bán qua **Google Search Ads (chạy chuyển đổi)** kết hợp bắt sóng tìm kiếm tự nhiên tên riêng sản phẩm/thương hiệu (**Search Intent Arbitrage**).
- **Case Study Chuẩn — `adamsmapofhistory.com`:**
  - Sản phẩm: 1 tờ biểu đồ lịch sử khổ lớn gập accordion (*Adams Synchronological Chart of Universal History*, xuất bản 1871 — **100% Public Domain**, không rào cản bản quyền gắt gao).
  - Số liệu thực chiến: AOV `$50` (giá lẻ `$39.99`, gói max `$179.97`), COGS hàng vật lý `35%` (`~$6.8` in + ship nhẹ/đóng gói tổng `~$17.5` ở quy mô nhỏ), chi `$800` Google Search Ads → `$5,600` doanh thu (**ROAS 7.0x**, **CVR 19.51%**, CPA `~$11.24–$12.38`, CPC TB `$2.19`, lãi ròng ước tính `~$2,476/ngày` sau Ads + COGS + 6.5% phí cổng thanh toán).
  - Lý do thắng: khách hàng gõ chính xác tên sản phẩm (`adams map of history`, `adams time chart`) với ý định mua cực cao nhờ có các đơn vị khác chạy Facebook/Display/SEO mồi thị trường sẵn; đối thủ cạnh tranh trên Google Search mỏng.

### 2. 6 Tiêu Chí Vàng Để Chấm Điểm "Giống Adams Map" (`adams_similarity_score`: 0–100)
| Trục chấm điểm | Điểm tối đa | Tiêu chuẩn đạt điểm cao |
|---|---:|---|
| **1. Định dạng 1 sản phẩm chủ lực (One-Product Hero)** | 20 | Web tập trung bán 1 sản phẩm định danh rõ (`≤ 8 SKU`, ưu tiên đúng `1 SP`), nhìn ảnh 3 giây hiểu ngay công dụng |
| **2. Hình thái & Cấu trúc Cost nhẹ** | 20 | Ưu tiên **Biểu đồ/Bản đồ/Poster khổ lớn gập nhẹ** (`COGS ≤ $8`) hoặc **PDF Số 100%** (`COGS $0`) hoặc **Vật lý mỏng/nhẹ** (`COGS ≤ 30% AOV`); tránh sách dày nặng tốn ship trừ khi AOV `≥ $79` |
| **3. Cầu tìm kiếm tên riêng sẵn có (≥ 1,000/tháng)** | 20 | Có cụm từ khoá tên sản phẩm / tên tác giả / khái niệm đặc thù tại Mỹ `≥ 1,000/tháng` trên Google Keyword Planner |
| **4. Độ hở Google Search & Sóng mồi Social** | 15 | Đang có sóng mạnh trên Meta/TikTok/YouTube/Affiliate tạo cầu, nhưng Google Search/Shopping còn ít đối thủ hoặc CPC `≤ $2.50` |
| **5. Khả năng đẩy AOV ≥ $50 (Bundle + Upsell)** | 15 | Giá bán đơn lẻ `≥ $37` và bán được gói 2–3 bản / quà tặng / kèm Order Bump PDF lên AOV `$50–$120` |
| **6. Độ thoáng bản quyền / Khả năng tự đóng gói sạch** | 10 | Public Domain (`<1931`), tác giả quá cố lâu năm, hoặc sản phẩm thuộc thể loại có thể tự thiết kế/biên soạn lại hợp lệ với brand riêng |

---

## Global Constraints & Anti-Goals

1. **Zero-dependency Python 3.11 runtime:** Toàn bộ server, bộ cào, cầu nối AI (`ai_brain.py`) và Google Ads API (`gads_keyword_client.py`) chạy bằng Python stdlib thuần (`urllib.request`, `sqlite3`, `json`, `csv`); KHÔNG bắt buộc `pip install` mới chạy được.
2. **Chống mất dữ liệu cũ tuyệt đối:** Mọi sản phẩm từ `hunter.db` (12), `hunter_v2.db` (20), `hunter_v3_oneproduct.db` (36) và đường dẫn 3 web local đã dựng trong `generated_sites/` PHẢI được giữ nguyên khi gộp sang `data/hunter_master.db`.
3. **Phân loại trung thực 4 định dạng sản phẩm (`product_form`):** Không bao giờ gắn nhãn `PDF` cho sản phẩm mà bản vật lý bán mạnh hơn (ví dụ: *Forgotten Home Apothecary*, *Lost Book of Remedies*, *Sustain Me*, *Home Doctor*). Phải gắn đúng `hybrid_physical_dominant` (Vật lý mạnh hơn + tặng/bán kèm PDF).
4. **Không bịa số liệu quảng cáo:** Không hiển thị `Bỏ trống` khi chưa kiểm tra Google Ads RPC; không bịa số lượng FB Ads. Mọi số Volume/CPC khi chưa nạp từ Keyword Planner phải ghi rõ nguồn `Ước tính tham chiếu` vs `Google Keyword Planner (Thật)`.
5. **ANTI-GOAL BẮT BUỘC — Không bẻ khoá Trendtrack hay vượt tường phí / CAPTCHA:** Tuyệt đối KHÔNG viết mã bẻ khoá, đánh cắp token/cookie, giả mạo phiên đăng nhập hay vượt paywall của **Trendtrack**, **BrandSearch Pro**, **Ahrefs**, hay vượt thử thách bảo mật của Meta Ad Library. Thay thế 100% bằng 4 nguồn tín hiệu công khai/chính chủ hợp lệ: Shopify Storefront JSON công khai + Similarweb Free Extension (nhập tay) + Google Ads Transparency + Meta Ad Library + Google Ads API chính chủ.
6. **Bảo vệ tài khoản Google Ads đang chi tiêu:** Không lưu mật khẩu Google dạng plain-text và không dùng bot click cào giao diện web Google Ads. Chỉ kết nối qua **Google Ads API OAuth2 chính thức** hoặc **Auto-Import file CSV** do chủ tài khoản tự xuất từ Keyword Planner.

---

## Review Focus (5 Tình Huống Dễ Gãy Cần Khoá Bằng Test)

1. **Sách vật lý có kèm PDF bonus bị nhận diện nhầm là `digital_only_pdf`:** Trang bán sách in `$37 + $9.90 shipping` có dòng `"Plus Free Digital PDF Bonus"` — bộ phân loại phải ưu tiên tín hiệu giao hàng vật lý (`shipping`, `printed book`, `hardcover`, `paperback`, `S&H`, `mailed to your door`) để gán `hybrid_physical_dominant`, không gán `digital_only_pdf`.
2. **Gộp 3 DB cũ bị trùng domain hoặc mất `local_preview_url`:** `adamsmapofhistory.com` tồn tại ở cả 3 DB cũ, trong khi `generated_sites/adams-map-of-history/index.html` đã có trên đĩa — script gộp phải deduplicate theo domain chuẩn hoá (`lowercase`, bỏ `www.`), giữ bản giàu thông tin nhất (có `gads_ar_id`, nhiều keywords hơn) và tự quét `generated_sites/` để khôi phục đủ 3 link `local_preview_url`.
3. **AI API trả về JSON bị bọc markdown hoặc thiếu trường trong 8 lớp phân tích:** Khi gọi Gemini/Claude/OpenAI sinh `analysis_json`, mô hình có thể trả về ````json ... ```` hoặc thiếu 1 key — parser trong `ai_brain.py` phải strip code fence an toàn, validate đủ 8 key bắt buộc và trả lỗi rõ ràng nếu API key chưa cấu hình (HTTP `400`, không crash server).
4. **Google Ads Transparency bị `HTTP 429` hoặc chưa cấu hình Google Ads API:** Hệ thống không được ghi đè trạng thái thành `0 mẫu Live / Bỏ trống` khi gặp `429` hoặc timeout; phải giữ nguyên trạng thái `Kiểm tra GAds ↗` và thông báo cooldown rõ trên UI.
5. **Trùng dữ liệu khi nạp từ 1,162 dòng Google Sheet (`raw_sheet_dump.json`):** Sheet chứa nhiều link con, link Amazon/Etsy hoặc store bán dưới `$35` — bộ lọc nạp từ Sheet phải chuẩn hoá về domain gốc, loại bỏ marketplace (`amazon.com`, `etsy.com`, `gumroad.com` trừ khi người dùng bật cho phép), và lọc đúng ngưỡng giá + kiểm tra SKU trước khi thêm vào DB.

---

## Kiến Trúc File & Phân Chia Trách Nhiệm

| File | Trạng thái | Trách nhiệm duy nhất |
|---|---|---|
| `d:\3. Drop\dropship-ads-hunter\migrate_merge_dbs.py` | **Tạo mới** | Hợp nhất `hunter.db` + `hunter_v2.db` + `hunter_v3_oneproduct.db` → `data/hunter_master.db`, khôi phục `generated_sites/*`, gán đúng `product_form` & `store_scope` cho toàn bộ dữ liệu cũ + mới |
| `d:\3. Drop\dropship-ads-hunter\harvester.py` | **Chỉnh sửa** | Nâng cấp `classify_product_form()` (4 tầng vật lý/hybrid/PDF), giữ bộ đếm `sku_count` 3 lớp, thêm `harvest_from_sheet_dump()` đọc `data/raw_sheet_dump.json` có lọc giá & 1-SP |
| `d:\3. Drop\dropship-ads-hunter\adams_hunter.py` | **Tạo mới** | Định nghĩa bộ chấm điểm `compute_adams_similarity()` (6 trục, 0–100) + danh mục mở rộng các ứng viên chuẩn `adamsmapofhistory.com` (Wall Charts, Accordion Timelines, Maps, Botanical/Anatomical Charts, Homeschool Prints) |
| `d:\3. Drop\dropship-ads-hunter\ai_brain.py` | **Tạo mới** | Bộ não AI thuần stdlib hỗ trợ **Gemini API (Search Grounding)** / **Claude API** / **OpenAI API**: phân tích sâu 8 lớp (`analyze_product_deep`) và tự săn kèo chuẩn Adams Map (`discover_adams_like_products`) |
| `d:\3. Drop\dropship-ads-hunter\gads_keyword_client.py` | **Tạo mới** | Kết nối **Google Ads API `KeywordPlanIdeaService`** (OAuth2 chính chủ) + quét tự động thư mục `data/gkp_inbox/*.csv` |
| `d:\3. Drop\dropship-ads-hunter\server.py` | **Chỉnh sửa** | Chuyển sang `data/hunter_master.db`, mở rộng schema + thêm các endpoint: `/api/ai-analyze`, `/api/ai-discover`, `/api/gads-api-fetch`, `/api/sync-gkp-inbox`, `/api/import-sheet-batch`, `/api/estimate-revenue` |
| `d:\3. Drop\dropship-ads-hunter\static\index.html` | **Chỉnh sửa** | Studio v4.0 UI: bộ lọc 4 định dạng + tab `Tất cả kho (Cũ + Mới)`, cột điểm `Khớp Adams`, Ngăn kéo phải 2 tab hiển thị **Bảng Phân Tích Sâu 8 Lớp** cực chi tiết, nút `AI Phân Tích Sâu` & `AI Săn Kèo Kiểu Adams Map`, modal cài đặt Gemini/Claude/OpenAI/Google Ads API |
| `d:\3. Drop\dropship-ads-hunter\tests\test_v4_suite.py` | **Tạo mới** | Bộ test tự động `unittest` kiểm chứng toàn bộ 6 Task và 5 tình huống Review Focus |

---

## Kế Hoạch Triển Khai Chi Tiết Theo Từng Task

### Task 1: Hợp Nhất Cơ Sở Dữ Liệu (`data/hunter_master.db`) & Schema v4.0

**Mục tiêu giải quyết:** Ý 1 (tách cột `product_form` 4 tầng) + Ý 2 (cột `analysis_json` 8 lớp) + Ý 5 (giữ trọn vẹn 100% kèo cũ từ `hunter.db`, `hunter_v2.db`, `hunter_v3_oneproduct.db` không mất 1 bản ghi nào).

**Files:**
- Create: `d:\3. Drop\dropship-ads-hunter\migrate_merge_dbs.py`
- Modify: `d:\3. Drop\dropship-ads-hunter\server.py` (schema `candidates`, `DB_PATH`, `upsert_candidate`)
- Test: `d:\3. Drop\dropship-ads-hunter\tests\test_v4_suite.py`

**Interfaces:**
- Produces in `server.py`:
  - `DB_PATH = DATA_DIR / "hunter_master.db"`
  - Các cột mới trong bảng `candidates`:
    - `product_form TEXT DEFAULT 'hybrid_physical_dominant'` (`physical_chart` | `physical_book_kit` | `hybrid_physical_dominant` | `digital_only_pdf`)
    - `physical_strength_note TEXT DEFAULT ''` (ghi rõ sản phẩm vật lý hay PDF là nguồn doanh thu chính)
    - `store_scope TEXT DEFAULT 'one_product_strict'` (`one_product_strict` | `one_product_bundle` | `multi_sku_catalog` | `pd_raw_archive`)
    - `source_origin TEXT DEFAULT 'curated'` (`legacy_v1` | `legacy_v2` | `oneproduct_v3` | `adams_wave_v4` | `sheet_import` | `ai_discovered`)
    - `adams_similarity_score INTEGER DEFAULT 0`
    - `volume_source TEXT DEFAULT 'estimated'` (`estimated` | `gkp_csv` | `gads_api`)
    - `analysis_json TEXT DEFAULT '{}'` (JSON chứa đủ 8 trường phân tích sâu)
    - `similarweb_monthly_visits INTEGER DEFAULT 0`
- Produces in `migrate_merge_dbs.py`:
  - `merge_legacy_databases(data_dir: Path, generated_dir: Path, target_db: Path) -> dict` (trả về `{merged_total, from_v1, from_v2, from_v3, restored_local_sites}`).

**Steps:**
- [ ] **Step 1: Viết unit test cho migration & deduplication**
  - Trong `tests/test_v4_suite.py`, tạo `test_merge_preserves_all_legacy_and_restores_sites()`: kiểm tra gộp 3 DB giả lập (có trùng `adamsmapofhistory.com` và các kèo độc nhất từ v1/v2/v3) không làm mất bất kỳ kèo độc nhất nào, giữ bản có `gads_ar_id`, và tự gắn lại `local_preview_url` cho thư mục tồn tại trong `generated_sites/`.
- [ ] **Step 2: Chạy test xác nhận FAIL**
  - Run: `python -m unittest tests.test_v4_suite.TestV4Suite.test_merge_preserves_all_legacy_and_restores_sites -v`
- [ ] **Step 3: Cập nhật schema v4 trong `server.py` và viết `migrate_merge_dbs.py`**
  - Cập nhật `init_db()` hỗ trợ `ALTER TABLE` an toàn nếu DB đã tồn tại; viết logic deduplicate theo `normalize_domain(competitor_domain)` (hoặc `slug` với archive.org), gộp bảng `keywords` không trùng, sửa lại `product_form` chuẩn cho toàn bộ kèo đã biết (`forgottenhomeapothecary.com`, `thelostbookofremedies.org`, `barbaraoneill.com`, `homedoctorbook.com`, `thelostsuperfoods.com`, `selfsufficientbackyard.org`, `nogridsurvivalprojects.org`, `lostfrontierbook.com`, `holisticguidetowellness.com`, `bookofwisdom.com`, `lilsouls.com`, `zodicat.store` → `hybrid_physical_dominant`; `hungryminds.com`, `thegroovd.com`, `mylifeinabook.com`, `remento.co`, `storyworth.com`, `theadventurechallenge.com` → `physical_book_kit`; `adamsmapofhistory.com`, `amazingbibletimeline.com`, `thehistomap.com`, `masterbooks.com`, `clarencelarkinbooks.com`, `foragersguide.com` → `physical_chart`; `stealthhealthcookbook.com`, `aussiefitnessbooks.com`, `jalalsamfit.com`, `tastyshredsrecipes.com`, `tedswoodworking.com`, `myshedplans.com`, `campervanwiringdiagram.com`, `braintraining4dogs.com`, `childrenlearningreading.com`, `stantaylor.com` → `digital_only_pdf`).
- [ ] **Step 4: Chạy migration thực tế lên `data/hunter_master.db` & xác minh test PASS**
  - Run: `python migrate_merge_dbs.py && python -m unittest tests.test_v4_suite.TestV4Suite.test_merge_preserves_all_legacy_and_restores_sites -v`
  - Expected: `merged_total >= 48` (không mất kèo nào từ v1/v2/v3), `restored_local_sites == 3`, test PASS.

---

### Task 2: Bộ Phân Loại Thực Chiến `Physical vs Hybrid vs PDF` & Ống Dẫn Khai Thác Google Sheet

**Mục tiêu giải quyết:** Ý 1 (không bao giờ đánh đồng sách vật lý có tặng PDF thành sách PDF) + Ý 5 (khai thác tiếp 1,162 dòng từ `data/raw_sheet_dump.json` để tăng tối đa số kèo thật).

**Files:**
- Modify: `d:\3. Drop\dropship-ads-hunter\harvester.py`
- Test: `d:\3. Drop\dropship-ads-hunter\tests\test_v4_suite.py`

**Interfaces:**
- Produces in `harvester.py`:
  - `classify_product_form(title: str, html_text: str, shopify_products: list[dict]) -> dict` trả về `{product_form, format_label, physical_strength_note, unit_cost_est, cost_tier}`
  - `extract_unscanned_sheet_candidates(sheet_json_path: Path, scanned_domains: set[str], limit: int = 20) -> list[dict]`
  - Cập nhật `inspect_competitor_store(domain: str)` gọi `classify_product_form(...)` và bảo vệ cờ `rate_limited` (không bao giờ ghi đè `google_search_ads` thành `0 mẫu Live` khi gặp HTTP 429).

**Steps:**
- [ ] **Step 1: Viết unit test khoá Review Focus #1, #4, #5**
  - `test_physical_with_pdf_bonus_classified_as_hybrid()`: HTML có `"Printed Book $37 + $9.90 S&H + Free Digital PDF Bonus"` → phải trả về `product_form == "hybrid_physical_dominant"` và `unit_cost_est > 0`.
  - `test_foldout_wall_chart_classified_as_physical_chart()`: HTML có `"37x45 wall chart laminated fold-out timeline"` → `product_form == "physical_chart"`.
  - `test_pure_digital_ebook_classified_as_digital_only()`: HTML chỉ có `"Instant PDF Download, Digital Ebook"` không có tín hiệu ship vật lý → `product_form == "digital_only_pdf"` và `unit_cost_est == 0.0`.
  - `test_sheet_extractor_filters_marketplaces_and_duplicates()`: loại bỏ `amazon.com`, `etsy.com`, `instagram.com`, các domain đã quét.
- [ ] **Step 2: Chạy test xác nhận FAIL**
  - Run: `python -m unittest tests.test_v4_suite -v`
- [ ] **Step 3: Cài đặt `classify_product_form()` và `extract_unscanned_sheet_candidates()` trong `harvester.py`**
  - Tín hiệu nhận diện vật lý: kiểm tra `requires_shipping == True` trong Shopify `products.json` (chính xác nhất!) + tập từ khoá HTML (`hardcover`, `paperback`, `physical copy`, `printed book`, `mailed to your door`, `shipping & handling`, `S&H`, `wall chart`, `laminated`, `poster`, `fold-out`, `accordion`, `inches`, `copybook`, `grooved`).
  - Tín hiệu nhận diện số: `instant download`, `pdf`, `ebook`, `digital guide`, `printable`.
  - Quy tắc quyết định: Có tín hiệu biểu đồ/poster/accordion → `physical_chart`; Có tín hiệu vật lý + có tín hiệu PDF → `hybrid_physical_dominant` (ghi chú rõ *"Vật lý là sản phẩm chủ lực (hút đơn chính), PDF là bonus/upsell"*); Chỉ có vật lý → `physical_book_kit`; Chỉ có số → `digital_only_pdf`.
- [ ] **Step 4: Chạy test xác nhận PASS**
  - Run: `python -m unittest tests.test_v4_suite -v`

---

### Task 3: Chuẩn Hoá Công Thức `adamsmapofhistory.com` & Đợt Săn Mới Sâu Theo Đúng Chuẩn Adams Map

**Mục tiêu giải quyết:** Ý 3 ("tạm lấy adamsmapofhistory làm sản phẩm chuẩn để tìm các sản phẩm tương tự") + Ý 5 (săn thêm nhiều sản phẩm mới chất lượng cao).

**Files:**
- Create: `d:\3. Drop\dropship-ads-hunter\adams_hunter.py`
- Modify: `d:\3. Drop\dropship-ads-hunter\seed_data.py` (bổ sung đợt ứng viên chuẩn Adams Map đã xác minh live)
- Test: `d:\3. Drop\dropship-ads-hunter\tests\test_v4_suite.py`

**Interfaces:**
- Produces in `adams_hunter.py`:
  - `compute_adams_similarity(candidate: dict) -> tuple[int, list[str]]` (tính điểm 0–100 theo đúng 6 trục chuẩn Adams Map + danh sách lý do ngắn gọn).
  - `ADAMS_SIMILAR_SEED_WAVE: list[dict]` — Bộ sản phẩm mở rộng đã kiểm chứng live tập trung sát DNA Adams Map:
    1. **Biểu đồ Lịch sử / Kinh Thánh / Niên biểu khổ lớn gập accordion hoặc treo tường** (cùng tệp khách homeschool, nhà thờ, giáo viên, người sưu tầm lịch sử Mỹ): VD *World History Wall Chart*, *Biblical Prophecy Fold-out Charts*, *Genealogy & Empire Timelines*, *Classic Public Domain Cartography / Pictorial Maps (1850–1930)*.
    2. **Biểu đồ chuyên môn khổ lớn & Bản in treo tường tự học** (cost in `~$5–$8`, bán `$39–$79`): biểu đồ thảo dược/cây thuốc Bắc Mỹ, biểu đồ giải phẫu/huyệt đạo cổ điển, biểu đồ sao & thiên văn cổ (*Urania's Mirror*, *Planisphere*), biểu đồ nốt nhạc/hoà âm khổ lớn cho người học guitar/piano, biểu đồ sinh tồn/nút thắt/câu cá không thấm nước.
    3. **Ấn phẩm 1 sản phẩm định danh riêng bán qua Google Search + Social** (mở rộng thêm các one-product stores mới kiểm chứng live `≥ $35`, `≤ 8 SKU`, đầy đủ cả 2 nhóm Vật lý nhẹ và PDF số).

**Steps:**
- [ ] **Step 1: Viết unit test cho `compute_adams_similarity()`**
  - `test_adams_map_scores_above_90_and_multi_sku_scores_lower()`: xác nhận `adamsmapofhistory.com` đạt `≥ 92/100`, `amazingbibletimeline.com` đạt `≥ 85/100`, còn web đa sản phẩm nhiều SKU giá rẻ đạt `< 55/100`.
- [ ] **Step 2: Săn kiểm chứng live đợt sản phẩm mới chuẩn Adams Map (mục tiêu thêm 15–25 sản phẩm live mới có thật)**
  - Quét `search_web` + xác minh live HTTP, số SKU, giá bán thật, ảnh bìa và phân loại đúng 4 tầng `product_form` cho từng ứng viên trước khi đưa vào `ADAMS_SIMILAR_SEED_WAVE`.
- [ ] **Step 3: Cài đặt `adams_hunter.py` và chạy nạp vào `data/hunter_master.db`**
  - Tính lại `adams_similarity_score` cho toàn bộ sản phẩm trong `hunter_master.db`.
- [ ] **Step 4: Chạy test & xác minh DB count**
  - Run: `python -m unittest tests.test_v4_suite -v`

---

### Task 4: Gắn Bộ Não AI (`ai_brain.py`) — Phân Tích Sâu 8 Lớp & Tự Săn Kèo Trong Tool

**Mục tiêu giải quyết:** Ý 2 (phân tích cực chi tiết: bản chất SP, điểm mạnh, điểm yếu, nền tảng chạy Ads, đối tượng khán giả, góc đánh thắng) + Ý 3 (gắn luôn bộ não AI vào tool để tự săn & chấm điểm sản phẩm theo chuẩn Adams Map).

**Files:**
- Create: `d:\3. Drop\dropship-ads-hunter\ai_brain.py`
- Modify: `d:\3. Drop\dropship-ads-hunter\server.py` (thêm `/api/ai-analyze`, `/api/ai-analyze-batch`, `/api/ai-discover`, lưu thêm `gemini_key` và `ai_provider` trong bảng `settings`)
- Test: `d:\3. Drop\dropship-ads-hunter\tests\test_v4_suite.py`

**Interfaces:**
- Schema chuẩn của `analysis_json` (8 lớp phân tích bắt buộc):
  ```json
  {
    "product_teardown": "Bản chất sản phẩm (vật lý hay PDF mạnh hơn, quy cách, điểm wow)",
    "adams_fit_verdict": "Vì sao giống/khác Adams Map & cửa thắng trên Google Search",
    "strengths": ["Điểm mạnh 1", "Điểm mạnh 2", "Điểm mạnh 3"],
    "weaknesses_and_attack": ["Điểm yếu đối thủ 1 -> Cách đánh thắng", "..."],
    "ad_platforms": {
      "google_search": "Mạnh / Yếu / Bỏ trống + giải thích",
      "google_shopping": "Tình trạng & dải giá",
      "meta_fb_ig": "Chiến lược creative/mồi cầu",
      "tiktok_reels": "Tín hiệu viral organic/paid",
      "youtube_vsl_affiliate": "VSL / ClickBank / Digistore24 nếu có"
    },
    "target_audience": {
      "demographics": "Độ tuổi, giới tính, vùng địa lý Mỹ",
      "buying_triggers": "Nỗi đau / dịp mua / lý do bấm mua ngay",
      "search_intent_profile": "Cách họ gõ từ khoá trên Google"
    },
    "copyright_and_risk": "Phân loại PD / Tự đóng gói / Rủi ro Trademark & cách làm sạch",
    "offer_and_upsell_plan": "Cấu trúc giá bán, gói bundle AOV $50-$120, Order Bump & OTO"
  }
  ```
- Produces in `ai_brain.py`:
  - `parse_strict_analysis_json(raw_text: str) -> dict` (xử lý markdown fence + kiểm đủ 8 trường).
  - `build_baseline_analysis(candidate: dict) -> dict` (bộ phân tích chuẩn nền chất lượng cao không tốn API cho toàn bộ kho dữ liệu hiện có, để ngay cả khi chưa điền API key thì mọi sản phẩm đã có bản phân tích 8 lớp chỉn chu!).
  - `call_llm_json(provider: str, api_key: str, system_prompt: str, user_prompt: str, enable_web_search: bool = False) -> dict`
    - Hỗ trợ 3 nhà cung cấp thuần stdlib:
      - `gemini`: `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent` (hỗ trợ bật `tools: [{"google_search": {}}]` để AI tự tìm web thật trên Google!).
      - `claude`: `https://api.anthropic.com/v1/messages` (`claude-opus-5-5` hoặc `claude-sonnet-4-6`).
      - `openai`: `https://api.openai.com/v1/chat/completions` (`gpt-4.1` / `o3-mini`).
  - `analyze_product_deep(candidate: dict, live_html: str, provider: str, api_key: str) -> dict`
  - `discover_adams_like_products(focus_prompt: str, existing_domains: list[str], provider: str, api_key: str, count: int = 8) -> list[dict]`

**Steps:**
- [ ] **Step 1: Viết unit test cho parser JSON, baseline 8 lớp và kiểm tra lỗi thiếu key**
  - `test_parse_strict_analysis_json_strips_fences_and_validates_8_keys()` (khoá Review Focus #3).
  - `test_baseline_analysis_returns_all_8_sections()` cho cả 4 loại `product_form`.
- [ ] **Step 2: Chạy test xác nhận FAIL**
  - Run: `python -m unittest tests.test_v4_suite -v`
- [ ] **Step 3: Cài đặt `ai_brain.py` và nối endpoint `/api/ai-analyze` & `/api/ai-discover` trong `server.py`**
  - Nạp sẵn bản phân tích sâu 8 lớp cho toàn bộ các sản phẩm trong `data/hunter_master.db` (đặc biệt biên soạn cực kỹ cho top kèo chuẩn Adams Map & top kèo 1 sản phẩm đang có).
  - Khi người dùng bấm **AI Phân Tích Sâu** trên 1 dòng: tool cào HTML live của domain đó + thông số hiện tại → gửi vào `ai_brain.py` → lưu bản phân tích 8 lớp cực sâu xuống `analysis_json` trong SQLite.
  - Khi người dùng bấm **AI Săn Kèo Kiểu Adams Map**: nhập chủ đề (hoặc dùng prompt chuẩn Adams Map mặc định) → `ai_brain.py` (đặc biệt mạnh với Gemini Search Grounding) trả về 5–10 domain ứng viên mới → tự động chạy qua `harvester.inspect_competitor_store()` kiểm chứng live giá, số SKU, phân loại 4 tầng → tính `adams_similarity_score` → lưu DB kèm phân tích 8 lớp!
- [ ] **Step 4: Chạy test xác nhận PASS**
  - Run: `python -m unittest tests.test_v4_suite -v`

---

### Task 5: Kết Nối Tài Khoản Google Ads (Volume & CPC Thật) + Bộ Ước Tính Doanh Thu Hợp Pháp Thay Thế Trendtrack

**Mục tiêu giải quyết:** Ý 6 (dùng tài khoản Google Ads đã chi tiêu check Volume & CPC tự động, an toàn tuyệt đối) + phương án thay thế hợp pháp cho Ý 4 (ước tính doanh thu & độ nóng không bẻ khoá Trendtrack).

**Files:**
- Create: `d:\3. Drop\dropship-ads-hunter\gads_keyword_client.py`
- Modify: `d:\3. Drop\dropship-ads-hunter\server.py` (thêm `/api/gads-api-fetch`, `/api/sync-gkp-inbox`, `/api/estimate-revenue`)
- Test: `d:\3. Drop\dropship-ads-hunter\tests\test_v4_suite.py`

**Interfaces:**
- Produces in `gads_keyword_client.py`:
  - `fetch_keyword_metrics_gads_api(keywords: list[str], config: dict, geo_id: str = "2840") -> list[dict]`
    - Gọi REST chính thức Google Ads API (`POST https://googleads.googleapis.com/v18/customers/{customer_id}:generateKeywordHistoricalMetrics`) bằng OAuth2 Access Token đổi từ `refresh_token` + `developer_token` + `login_customer_id`.
    - Trả về đúng `{keyword, volume, cpc_low, cpc_high, competition, monthly_trend}` (mặc định US = geo `2840`, English = `1000`), lọc `volume >= 1000`, gắn `volume_source = "gads_api"`.
  - `sync_gkp_inbox_folder(inbox_dir: Path) -> list[dict]`
    - Tự quét mọi file `.csv`/`.tsv` anh iu thả vào `d:\3. Drop\dropship-ads-hunter\data\gkp_inbox\` sau khi xuất từ tài khoản Google Ads đã login sẵn trên Chrome → gọi `gkp_parser.parse_gkp_csv_bytes()` → tự khớp và cập nhật `volume_source = "gkp_csv"` vào DB.
  - `estimate_store_revenue_transparent(monthly_visits: int, aov: float, product_form: str, active_ads_signal: str) -> dict`
    - Công thức ước tính minh bạch dựa trên Similarweb Free traffic × dải CVR chuẩn ngách (`1.5%–3.2%` cho physical/hybrid, `2.0%–4.5%` cho digital PDF, nhân hệ số điều chỉnh khi có Search/Social ads active) → trả về dải doanh thu tháng minh bạch thay thế Trendtrack một cách hợp pháp.

**Steps:**
- [ ] **Step 1: Viết unit test cho Google Ads API response parser, `gkp_inbox` sync và công thức ước tính doanh thu**
  - `test_gads_api_response_parses_micros_and_filters_ge_1000()`: xác nhận `lowTopOfPageBidMicros = 1650000` chuyển thành `$1.65` và lọc đúng `avgMonthlySearches >= 1000`.
  - `test_revenue_estimator_transparent_bounds()`: kiểm tra tính đúng dải min–max doanh thu từ traffic × CVR × AOV.
- [ ] **Step 2: Chạy test xác nhận FAIL**
  - Run: `python -m unittest tests.test_v4_suite -v`
- [ ] **Step 3: Cài đặt `gads_keyword_client.py` và nối vào `server.py`**
  - Tạo sẵn thư mục `d:\3. Drop\dropship-ads-hunter\data\gkp_inbox\` kèm file hướng dẫn 3 dòng `README_THA_FILE_GKP_VAO_DAY.txt`.
- [ ] **Step 4: Chạy test xác nhận PASS**
  - Run: `python -m unittest tests.test_v4_suite -v`

---

### Task 6: Nâng Cấp Giao Diện Studio v4.0 (`static/index.html`) & Kiểm Chứng Trực Quan

**Mục tiêu giải quyết:** Hiển thị trọn vẹn toàn bộ nâng cấp của 5 Task trên trong giao diện Swiss Minimalist sắc nét, ngăn nắp, không rối mắt.

**Files:**
- Modify: `d:\3. Drop\dropship-ads-hunter\static\index.html`

**Thay đổi cụ thể trên UI:**
1. **Thanh điều hướng trái (Sidebar Saved Views — Cập nhật sắc gọn):**
   - `Tất cả kho (Cũ + Mới)` — xem toàn bộ sản phẩm không mất kèo nào
   - `Chuẩn Adams Map (≥ 80đ)` — ưu tiên các kèo sát DNA `adamsmapofhistory.com` nhất
   - `Web 1 sản phẩm` (`≤ 8 SKU`) & `Đúng 1 sản phẩm duy nhất` (`1 SP`)
   - `Biểu đồ / In nhẹ` (`physical_chart`)
   - `Vật lý mạnh + PDF` (`hybrid_physical_dominant`)
   - `100% PDF Số ($0 Cost)` (`digital_only_pdf`)
   - `Đang chạy Google Ads` / `Đã dựng Web Local`
   - Thêm nút nổi bật thứ 2 ngay dưới nút xanh: **`AI Săn Kèo Kiểu Adams Map`** (mở modal cho phép chọn ngách/mô tả chuẩn Adams Map → AI tự săn + kiểm chứng live + phân tích 8 lớp!).
2. **Bảng dữ liệu chính (giữ chuẩn 8 cột khoá 100vh không vỡ khung):**
   - Cột **Giá & Hình thái** hiển thị chuẩn xác 4 nhãn màu phân biệt:
     - `Biểu đồ khổ lớn · ~$6.8` (ngọc lục bảo)
     - `Vật lý mạnh + PDF · ~$6.0` (xanh dương/hổ phách — nhìn phát biết ngay bản vật lý là chủ lực!)
     - `Sách/Kit vật lý · ~$12` (xám đậm)
     - `100% PDF Số · Cost $0` (xanh lá sáng)
   - Cột **Điểm Win** hiển thị thêm dòng phụ nhỏ `Khớp Adams 96/100` để ưu tiên đúng hướng sản phẩm anh iu muốn.
   - Cột **Cầu tìm kiếm** hiển thị chấm xanh nhỏ `GKP Thật` nếu Volume/CPC đã đồng bộ từ tài khoản Google Ads của anh iu, khác với `Ước tính`.
3. **Ngăn kéo phải (`Slide-Over Inspector Drawer · 580px`) nâng cấp thành 2 Tab sạch sẽ:**
   - **Tab 1 — Phân tích chiến lược 8 lớp (Mở mặc định khi bấm vào dòng):**
     - Nút **`AI Phân Tích Sâu Lại`** (chạy live qua Gemini/Claude/OpenAI).
     - Hiển thị trực quan thành các khối gọn: (1) Bản chất SP & Vật lý vs PDF, (2) Chấm điểm khớp Adams Map (6 trục), (3) Điểm mạnh vs Điểm yếu & Góc đánh thắng (2 cột so sánh), (4) Bản đồ 5 nền tảng Ads (Google Search / Shopping / Meta / TikTok / YouTube VSL), (5) Chân dung khán giả mục tiêu (nhân khẩu học, lý do mua, hành vi search), (6) Bản quyền & Cách làm sạch, (7) Phễu Offer & Upsell AOV `$50–$120`.
   - **Tab 2 — Từ khoá GKP, Doanh thu, P&L & Dựng Web:**
     - Bảng từ khoá ≥ 1,000 + nút **`Lấy Volume/CPC qua Google Ads API`** + nút **`Copy từ khoá`**.
     - Ô nhập nhanh **Traffic tháng Similarweb Free** → tự động tính dải **Doanh thu ước tính minh bạch** và lưu DB.
     - Ghi chú FB Ads, P&L nhanh và Trạm Dựng Web Local 1-Click.
4. **Modal `Cấu hình API` nâng cấp đầy đủ 2 nhóm:**
   - **Nhóm Bộ Não AI:** Chọn nhà cung cấp mặc định (`Gemini 2.5 Pro + Search Grounding` / `Claude Opus 5.5` / `OpenAI`), điền `Gemini API Key`, `Anthropic API Key`, `OpenAI API Key`.
   - **Nhóm Google Ads API (Tài khoản đã chi tiêu):** Điền `Developer Token`, `Customer ID`, `Login Customer ID (MCC)`, `OAuth Client ID`, `Client Secret`, `Refresh Token` (kèm hướng dẫn 4 bước ngắn lấy token chính chủ, hoặc dùng tab **Đồng bộ thư mục `gkp_inbox/`** nếu muốn xuất CSV thủ công trước).

**Steps:**
- [ ] **Step 1: Cập nhật `static/index.html` đủ 4 hạng mục trên**
- [ ] **Step 2: Khởi động lại server tại `http://127.0.0.1:8765` và kiểm chứng tự động**
  - Run: `python -m py_compile server.py harvester.py adams_hunter.py ai_brain.py gads_keyword_client.py migrate_merge_dbs.py && python -m unittest discover -s tests -v`
- [ ] **Step 3: Kiểm chứng giao diện trực quan bằng Playwright (`1440×900`, Light & Dark mode)**
  - Kiểm tra `0` lỗi Console, kiểm tra chuyển bộ lọc 4 định dạng + `Tất cả kho (Cũ + Mới)`, bấm mở Ngăn kéo phải chụp ảnh xác nhận 8 lớp phân tích hiển thị sắc nét, mở modal `AI Săn Kèo` và `Cấu hình API` kiểm tra bố cục không tràn khung.

---

## Thứ Tự Ưu Tiên Thực Thi (Nếu Chia Nhịp)
- **Đợt 1 (Nền tảng dữ liệu đúng hướng — Task 1 + Task 2 + Task 3):** Chỉnh lại toàn bộ phân loại Vật lý vs PDF, gộp sạch 100% kèo cũ + săn thêm đợt mới chuẩn `adamsmapofhistory.com`.
- **Đợt 2 (Bộ não AI & Phân tích 8 lớp + Google Ads — Task 4 + Task 5):** Gắn AI phân tích sâu 8 lớp + AI tự săn kèo + kết nối Google Ads API / `gkp_inbox`.
- **Đợt 3 (Giao diện Studio v4.0 — Task 6):** Đưa toàn bộ dữ liệu & nút bấm lên UI sạch sẽ, kiểm chứng Playwright 0 lỗi.
