# Báo Cáo Kiểm Toán Toàn Diện 7 Agent: `https://www.forgottenapothecarybook.com/` & Phán Quyết Google Ads

> **Ngày kiểm toán:** 01–02/12/2026 | **Đội hình thực thi:** 1 AI Lead (`Gemini 4 Hydrogen`) + 5 Execution Workers (W1–W5) + 1 Continuous QA Monitor (W6)  
> **Trạng thái kho Tool:** Đã nạp mới thành **`id=79`** (`forgottenapothecarybook.com`) & cập nhật **`id=15`** (`forgottenhomeapothecary.com`) vào `data/hunter_master.db` (**79/79** kèo, hiển thị tại `http://127.0.0.1:8765/`).

---

## 1. Bản chất Trang Web, Chủ Sở Hữu & Nền Tảng Kỹ Thuật
- **KHÔNG phải site affiliate nhỏ hay Shopify dropship:** `forgottenapothecarybook.com` (`301` → `www.forgottenapothecarybook.com`, đăng ký RDAP **`26/02/2026`**, GoDaddy, Cloudflare `ELSA/NILE.NS.CLOUDFLARE.COM`) là **phễu trả phí chính hãng thứ cấp ("FHA Global Support") do chính nhà xuất bản `GLOBAL BROTHER SRL` (Bucharest, Romania)** vận hành trực tiếp, song song với phễu gốc `forgottenhomeapothecary.com`.
- **Bằng chứng sống trong mã nguồn:**
  - `/terms-and-conditions` (hiệu lực 06/2026) & `/privacy-policy` ghi đích danh **`GLOBAL BROTHER SRL`**, luật **Romania**, email `support@forgottenhomeapothecary.com` & `support@theplantbook.com`, kho hoàn hàng Mỹ `2515 Waukegan Rd, PMB 45933, Bannockburn, IL 60015`, và công khai: **`CLAUDE DAVIS IS A PSEUDONYM WHICH OUR WRITERS USE...`**.
  - Nền tảng **Checkout Champ WebBuilder v2** (`campaign=121`, `whitelabelId=10`, Adyen `GlobalBrother RO`, Apple Pay `Global Brother`, PayPal Vault `8YF4HDDXB7XLA`, Klarna) — **không phải Shopify** nên Trendtrack không X-Ray được `/products.json`.
  - Gắn `<meta name="robots" content="noindex">` (chỉ chạy Paid Ads, chặn SEO), chung **Meta Pixel `725826429670873`**, **GTM `GTM-WP3LJ2RN`**, **GA4 `G-3ZQ5LZBNG6`**, **Google Ads Tag `AW-16752481245`**, Wistia VSL (`nzggoyb1vg`) và sót placeholder tiếng Romania `"Cod poștal"`.

## 2. Cấu Trúc Sản Phẩm, Giá Bán & Cây Upsell Thật (`/checkoutsup` & `/index.js`)
- **Sản phẩm lõi:** Sách in bìa mềm màu **288 trang** (*Forgotten Home Apothecary: 250 Powerful Remedies at Your Fingertips*) + **4 quà tặng số miễn phí** (1 bộ video + 3 PDF host trên `askaprepper.com`).
- **Front-End (0 Order Bump trước thanh toán — dùng 3 gói số lượng + coupon `X24BL44`):**
  - `1 cuốn`: **`$37.00`** + **`$9.99` ship** = **`$46.99`** (giá neo `$173.00`, 78% Off)
  - `2 cuốn`: **`$68.54`** (Free Ship, giá neo `$346.00`)
  - `3 cuốn`: **`$88.23`** (Free Ship, giá neo `$519.00`)
- **Cây 1-Click OTO & Gói Định Kỳ Sau Thanh Toán:**
  - **OTO1 (`/ups1sup`):** *FHA Library* (14 PDF) — **`$79.00`**
  - **OTO2 (`/ups2Ysup`):** *The Lost Remedies Academy* (Video + Guide) — **`$39.00`**
  - **OTO3A / 3B:** *Academy Library* **`$68.00`** / *Lost Books Bundle* **`$49.00`** (Downsell `/upsUDsup`: **`$29.00`** gộp 2 bộ)
  - **OTO4 (`/mpYYYsup`):** *Lost Skills University Masterpass* — **`$57.00` năm đầu → gia hạn tự động `$96.00/năm` (`$8/tháng`)**

## 3. Meta Ad Library, Google Ads Transparency & Google Keyword Planner Hoa Kỳ Thật
- **Meta Ad Library:** Dồn gần như toàn bộ quảng cáo active sang `forgottenapothecarybook.com`: **`~190` mẫu active tại Mỹ** (`~200` toàn cầu, **`~4,500` mẫu** tổng active + inactive từ 07/2026) qua ít nhất 2 fanpage chính (*The Forgotten Home Apothecary* EN `/book` & *Die Vergessene Hausapotheke* DE `/buch`). Domain gốc `forgottenhomeapothecary.com` hiện có **`0` ads active** trên Meta.
- **Google Ads Transparency (`AR09092908660027293697` — `SC GLOBAL BROTHER SRL`, Romania):**
  - Đang chạy **`42 ads` US (`53` toàn cầu)** trỏ về `forgottenapothecarybook.com/offer` & `/` (YouTube/Discover VSL + Search).
  - Đang chạy **`35 ads` US (`36` toàn cầu)** trỏ về `forgottenhomeapothecary.com/gg-quiz/`.
  - Tổng hệ sinh thái nhà xuất bản trên hồ sơ này: **`~300 ads` US**.
- **Google Keyword Planner Hoa Kỳ (Account `352-044-5342`, Nov 2025 – Oct 2026, USD):**

| Từ khoá (US) | Volume/tháng | 3 Tháng | YoY | Cạnh tranh | Bid Đầu Trang (Thấp – Cao) |
|---|---:|---:|---:|:---:|---:|
| `forgotten home apothecary` | **14,800** | -33% | **-80%** | Cao | `$0.26 – $1.82` |
| `apothecary book` | **8,100** | +23% | -33% | Cao | `$0.21 – $0.98` |
| `forgotten home apothecary book` | **5,400** | -16% | **-76%** | Cao | `$0.22 – $1.29` |
| `herbal remedies book` | **5,400** | 0% | -33% | Cao | `$0.22 – $2.45` |
| `medicinal herbs book` | **5,400** | 0% | -33% | Cao | `$0.22 – $2.45` |
| `the lost book of herbal remedies` | **2,900** | -46% | -64% | Cao | `$0.18 – $0.89` |
| `forgotten apothecary` | **880** | 0% | -64% | Cao | `$0.25 – $1.60` |
| `forgotten apothecary book` | **480** | 0% | +23% | Cao | `$0.23 – $1.26` |
| **Tổng 8 từ khoá** | **43,360** | — | **Giảm sâu** | **100% Cao** | **`$0.18 – $2.45`** |

## 4. Kiểm Toán Bản Quyền, Chính Sách Google Ads/GMC & Kinh Tế Đơn Vị
1. **Bản quyền & Thương hiệu (`NO-GO`):** Sách xuất bản **10/2024** (`ISBN 979-8988024095`, `979-8991792066`, `978-1970276893`) của tác giả đang sống **Dr. Nicole Apelian** (`Life + 70`) + bút danh **Claude Davis**. Đã đăng ký **USPTO `#7,943,781` & `#8,065,574`**, Hải quan Mỹ **CBP `COP 25-00391`**, USCO **`TXu 2-445-163`** và khởi kiện liên bang nhiều shop nhái tại Mỹ. **Không phải Public Domain `<1931`.**
2. **Rào cản Google Ads & GMC (4 tầng khóa tài khoản):**
   - **Y tế / Thuốc chưa duyệt (`Unapproved Substances` & `Health in Personalized Advertising`):** Trang bán hàng chứa dày đặc cụm nhạy cảm (*"Amish Amoxicillin"*, *"Nature's Aspirin"*, *"Clot-Dissolving Syrup"*, *"early-stage diabetes"*, *"High blood pressure"*, *"Cataracts"*, *"Improves memory by up to 75%"*), khiến Google từ chối hoặc khóa remarketing/PMax và GMC đánh rớt thành thực phẩm chức năng chưa duyệt.
   - **Dark Patterns / Misrepresentation:** Tồn kho giảm giả (`60 -> 28`), đếm ngược `50m`/`05:00` reset, gạch giá `$173 -> $37`, trang `noindex` thiếu cấu trúc store chuẩn.
   - **GMC Shopping cấm Media số:** Treo *"4 FREE Bonuses (Videos + 3 PDF)"* khiến Shopping đánh lỗi `Unsupported shopping content`.
   - **Bridge Page Affiliate:** Đẩy bridge page mỏng về ClickBank (`vendor=HOMEAPOTHE`) / Digistore24 rất dễ dính `Circumventing Systems`.
3. **Kinh tế đơn vị Google Search (Âm tiền nếu bán như đối thủ):**
   - Landed COGS in Offset số lượng lớn + USPS Media Mail 2026 2–3 lb (`$5.13–$5.86`) + pack = **`$12.50`** (POD màu tốn **`$15.34–$31.04`**).
   - Trừ hoàn giữ sách ~8% & phí cổng, **Max CPA** chỉ còn **`$29.07`** (đơn lẻ `$46.99`) đến **`$35.31`** (AOV phễu `$54.00`). Ở Google Search CPC `$0.80–$1.80` (generic tới `$2.45`) & CVR `1.5%–3.0%` (`CAC giữa ~$57.78`), **mỗi đơn lỗ ròng `-$22.46` đến `-$28.71`** (đối thủ sống nhờ Video Meta + chuỗi OTO $29–$79 + gói `$96/năm`, không phải bán lẻ 1 cuốn trên Google Search).

## 5. Phán Quyết & Phương Án Chuyển Hướng Clean-Room (`<=1930`)
- **KHÔNG (NO-GO)** chạy Google Ads trực diện cho sách/mô hình `forgottenapothecarybook.com` kể cả khi mượn ruột PD `<1931` mà giữ nguyên câu chữ chữa bệnh/scarcity/4 bonus số.
- **NẾU MUỐN LÀM NGÁCH THẢO DƯỢC (Chỉ nên xếp Đợt 3, sau Đợt 1–2 & sau `#13 Guitar`, `#15 Escoffier`, `#16 Periodic Table`):**
  1. Dùng tài liệu **Public Domain `<= 1930`** (*Culpeper's Complete Herbal 1813/1814*, *King's American Dispensatory 1898/1905*, *Sturtevant's Notes on Edible Plants 1919*; tránh *Maud Grieve 1931* cho tới `01/01/2027`).
  2. Tái định vị sang **Botanical Art Poster / Culinary & Historical Field Wall Chart** (`18"×24"` hộp vuông `21.5"` để `$0` phụ thu USPS, Max CPA `$38.39`).
  3. **Xóa sạch 100% tên bệnh & tên thuốc**, bỏ `PDF/Video Bonus` khỏi trang Shopping, gắn **ISBN-13 Bowker riêng** và dựng storefront index chuẩn.
