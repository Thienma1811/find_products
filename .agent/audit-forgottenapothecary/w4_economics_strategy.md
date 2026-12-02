# Báo Cáo Kiểm Toán Kinh Tế Đơn Vị, Doanh Thu & Chiến Lược Pivot: `forgottenapothecarybook.com` (Worker 4)

> **Tác giả:** Worker 4 — Unit Economics, Spend/Revenue & Strategic Pivot Analyst (`PLAN-forgottenapothecary-audit.md`)  
> **Đối tượng thụ hưởng:** Anh Dũng iu & AI Lead (`squad-7-agent-template`)  
> **Ngày kiểm toán:** 01/12/2026  
> **Nguồn dữ liệu thực chứng đã kiểm tra (Read-only):**
> - SQLite Master DB: [hunter_master.db](file:///d:/3.%20Drop/dropship-ads-hunter/data/hunter_master.db) (đối chiếu trực tiếp `id=5, 15, 30, 36, 38`, `id=1` Adams Map, `id=10` Escoffier, `id=55` Periodic Table, `id=56` Guitar và bảng xếp hạng `1..16`)
> - Playbook nội bộ: [w5_highlighted_9_playbook.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-bible/w5_highlighted_9_playbook.md) (dòng 97–110 về `#12 Culpeper & Thảo dược 1919` + ma trận USPS 2026 & GMC) & [w4_gkp_and_ranking.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-bible/w4_gkp_and_ranking.md)
> - Dữ liệu web/thị trường thực tế: `forgottenapothecarybook.com`, `forgottenhomeapothecary.com` (Global Brother SRL / ClickBank `vendor=HOMEAPOTHE` / Digistore24 `checkout-ds24.com`), Semrush traffic metrics, bảng giá USPS Media Mail 2026 & Amazon KDP / IngramSpark 288-page color print rates.

---

## TÓM TẮT ĐIỀU HÀNH (EXECUTIVE VERDICT)

1. **`forgottenapothecarybook.com` là domain phễu mirror mới (đăng ký giữa 2026) thuộc hệ sinh thái `Global Brother SRL` (`forgottenhomeapothecary.com` — sách *The Forgotten Home Apothecary*, 288 trang, tác giả Dr. Nicole Apelian).**
2. **Kinh tế đơn vị trên Google Search Ads bị ÂM nếu chạy trực diện:** Ở mức giá lẻ **$37.00 + $9.99 ship ($46.99)** (hoặc AOV phễu **$54.00**), sau khi trừ in sách 288 trang màu + ship USPS Media Mail 2–3 lb (`$5.13–$5.86`) + đóng gói + tỷ lệ hoàn 8% (cam kết 60 ngày giữ sách vẫn hoàn tiền) + phí cổng thanh toán, **Max CPA chỉ đạt `$29.07` (đơn lẻ) đến `$35.31` (có OTO)**. Với **CPC Google Search `$0.80–$1.80`** và **CVR `1.5%–3.0%`**, **CAC trung bình là `$57.78`** $\rightarrow$ **lỗ ròng `-$22.46` đến `-$28.71/đơn`**.
3. **Lý do đối thủ vẫn có lời nằm ở kênh Social/Native/Affiliate + Continuity Backend, KHÔNG phải Google Search thuần:** `Global Brother SRL` đẩy traffic qua Meta Video Ads, Taboola/Outbrain và mạng Affiliate ClickBank (`HOMEAPOTHE`) / Digistore24 (`checkout-ds24.com`, chia hoa hồng 50%–75% cho affiliate), kèm OTO `$47–$67` và gói membership `$27–$37/tháng`.
4. **Quyết định rõ ràng cho Anh Dũng iu:**
   - **Option A (Clone/Chạy trực tiếp mô hình `forgottenapothecarybook.com`):** **NO-GO (DỪNG TUYỆT ĐỐI)** — Đụng bản quyền/thương hiệu 2024–2026, dính bẫy *Google Ads Bridge Page* + *Healthcare & Medicines Policy*, và âm đơn vị kinh tế trên Google Search.
   - **Option B (Rebuild Clean-Room từ PD `<1931` — *Culpeper 1813/1814*, *Sturtevant 1919*, *King's 1898* — chuyển sang *Botanical Illustration Wall Chart / Field Guide*):** **CONDITIONAL PIVOT (ĐỢT 3)** — Khắc phục được 100% bản quyền & đưa **Max CPA lên `$38.39` (Break-even ROAS `1.35x`)**, né được `$4.50–$10.00` phụ thu USPS nếu đóng hộp vuông `21.5"`. Tuy nhiên **chỉ triển khai ở Đợt 3** và bắt buộc kéo CSV Google Keyword Planner thật trước vì hiện tại từ khóa PD sạch trong DB (`id=5`) mới ghi nhận `150/tháng` tại Mỹ (`culpepers complete herbal` `140` + `edible wild plants chart` `10`).
   - **Option C (So với Wave 1–3 hiện có trong DB `1..16`):** **Không đẩy Herbal lên trước Wave 1 & Wave 2.** Ưu tiên tuyệt đối vẫn là **Đợt 1 (`#1 Adams Map 1871`, `#2 Clarence Larkin 1918`, `#3 Campervan 12V PDF`, `#4 Woodworking/Coop PDF`)** và **Đợt 2 (`#5–#10` PDF `$0` COGS)**. Ngay trong **Đợt 3**, các kèo **`#13 Guitar (id=56)`**, **`#15 Escoffier 1907 (id=10)`** và **`#16 Periodic Table (id=55)`** vẫn an toàn tài khoản Google Ads hơn `#12 Herbal` vì **0% rủi ro khóa tài khoản do chính sách Y tế**.

---

## 1. MÔ HÌNH LƯU LƯỢNG, CHI PHÍ QUẢNG CÁO & DOANH THU ƯỚC TÍNH

### 1.1. Thực Trạng Hạ Tầng & Dữ Liệu Thật Về `forgottenapothecarybook.com`
Qua đối chiếu web intelligence & hồ sơ vận hành của hệ sinh thái *Forgotten Home Apothecary*:
- **Quan hệ domain:** `forgottenapothecarybook.com` (đăng ký giữa năm 2026 — tuổi domain non, thứ hạng baseline thấp trên công cụ đo traffic công cộng) dùng chung pháp nhân vận hành **Global Brother SRL** (trụ sở tại Bucharest, Romania), chung email CSKH (`support@forgottenhomeapothecary.com`), chung chính sách **ship `$9.99` cho 1 cuốn sách vật lý / miễn phí ship khi mua 2–3 cuốn / bảo hành 60 ngày giữ sách hoặc hoàn tiền** với domain chính `forgottenhomeapothecary.com`.
- **Lưu lượng & hành vi đo được trên domain chính `forgottenhomeapothecary.com` (Semrush):**
  - **Traffic hàng tháng:** Biến động theo chiến dịch paid ads — khoảng **10.9K lượt (tháng 7) $\rightarrow$ 19.5K lượt (tháng 9) $\rightarrow$ 14.1K lượt (tháng 10)**.
  - **Địa lý:** **~76.5% từ Mỹ (US)**, ~10% từ Anh (UK), ~2.1% Brazil, ~1.9% Hà Lan.
  - **Nguồn traffic:** ~42% Direct/Bookmark/Email, phần lớn còn lại từ **Social referrals (`l.facebook.com`)**, Native Ads và mạng Affiliate; nút thanh toán đẩy qua cổng **`checkout-ds24.com` (Digistore24)** hoặc **ClickBank (`vendor=HOMEAPOTHE`)**.
  - **Hành vi phễu VSL/Long-form Sales Letter:** Thời gian ở lại trang trung bình rất cao (**07:13 phút**), **Bounce Rate ~95%**, **~1.05 trang/phiên** — đặc trưng điển hình của trang bán hàng 1 trang dài (VSL + long copy): khách đọc/xem 7 phút rồi mua ngay hoặc thoát.
- **Cấu trúc giá & hoa hồng Affiliate (khi chạy qua ClickBank / Digistore24):**
  - **Front-End (FE):** **$37.00** (+ `$9.99` ship nếu mua 1 bản in = **$46.99**; miễn ship nếu mua 2–3 bản hoặc bản số).
  - **Order Bump:** **`$9–$19`** (cheat sheet / bản PDF tải ngay / hướng dẫn phụ).
  - **Upsell 1 (OTO1):** **`$47–$67`** (bộ mở rộng, masterclass, sách bổ trợ như *Lost Book of Herbal Remedies* / *Forager's Guide*).
  - **Upsell 2 (OTO2 / Continuity):** **`$27–$37/tháng`** hoặc gói năm.
  - **Affiliate Payout (ClickBank / Digistore24):** Hoa hồng chuẩn ngách info-health/survival trên 2 mạng này thường là **50%–75% rev-share** trên FE + OTO, tương đương **`$20–$50+` cho mỗi đơn FE** (cao hơn nếu khách mua thêm OTO/continuity).

### 1.2. Đối Chiếu Dữ Liệu DB Nội Bộ (`id=5, 15, 30, 36, 38`)
| DB ID | Sản phẩm / Domain đối thủ | Nguồn Volume | Volume DB | CPC DB | Giá lẻ (`sale_price`) | Bundle max | Target AOV | COGS ước tính DB | Win Score | Doanh thu ước tính DB (toàn thương hiệu) |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **5** | *North American Edible & Medicinal Wild Plants* (`lostbookofherbalremedies.com` · PD 1919) | **GKP Thật US** (`culpepers complete herbal` `140` + `edible wild plants chart` `10`) | **150** | **$0.38** | `$34.99` | `$34.99` | `$49.00` | `$5.80` | 92 | `$95,000 – $160,000` *(mục tiêu cả phễu)* |
| **15** | *Forgotten Home Apothecary* (`forgottenhomeapothecary.com`) | `estimated` | **92,000** | **$1.24** | `$37.00` (+`$9.90` ship) | `$97.00` | `$54.00` | `$5.80` | 96 | `$180,000 – $350,000` |
| **30** | *The Lost Book of Herbal Remedies* (`thelostbookofremedies.org`) | `estimated` | **74,000** | **$1.26** | `$37.00` | `$87.00` | `$52.00` | `$5.80` | 95 | `$250,000+` |
| **36** | *The Forager's Guide to Wild Foods* (`foragersguide.com`) | `estimated` | **29,000** | **$1.14** | `$37.00` | `$74.00` | `$50.00` | `$5.80` | 91 | `$120,000 – $200,000` |
| **38** | *The Holistic Guide to Wellness* (`holisticguidetowellness.com`) | `estimated` | **24,000** | **$1.24** | `$37.00` | `$74.00` | `$49.00` | `$5.80` | 90 | `$95,000 – $160,000` |

> **Cảnh báo Điểm mù DB (`estimated` vs `gkp_csv`):** Tương tự kết quả kiểm toán `w4_gkp_and_ranking.md` trên `amazingbibletimeline.com` (DB `estimated` thổi phồng `20.6x` so với GKP thật), toàn bộ 4 dòng `id=15, 30, 36, 38` đều đang dùng `volume_source = 'estimated'` — **chưa phải số GKP thật**. Riêng `id=5` có 2 từ khóa GKP thật tại Mỹ cho thấy cầu tìm kiếm tự nhiên cho tên sách PD (`culpepers complete herbal`) chỉ đạt `140/tháng`, chứng minh lượng tìm kiếm `forgotten home apothecary` nếu cao là **cầu bị động được tạo ra bởi ngân sách Meta/Native/Affiliate**, không phải cầu hữu cơ tự nhiên cho ngách poster PD.

### 1.3. Mô Hình Ngân Sách Ads & Doanh Thu Tháng Ước Tính (Phân Tách Theo Tầng Domain)
Dựa trên tỷ trọng **~60% traffic trả phí/social/affiliate** (tương ứng ~40–42% Direct/Email trên Semrush), chi phí click blended kênh Social/Native/Brand (`$0.55–$0.75`), tỷ lệ chuyển đổi VSL (`2.0%–3.8%`) và AOV phễu thực tế (`$52–$64`):

| Kịch bản vận hành | Visits / tháng | Tỷ lệ Paid (~60%) & CPC giả định | Chi phí Ads / Media Spend ước tính | CVR VSL | Số đơn / tháng | AOV phễu | **Doanh thu gộp / tháng** | Ghi chú thực chứng |
|---|---:|---|---:|---:|---:|---:|---:|---|
| **1. Domain mirror mới `forgottenapothecarybook.com`** *(khởi động)* | `3,000` | `1,800` clicks @ `$0.75` | **`$1,350 / th`** | `2.0%` | `60` | `$52.00` | **`$3,120 / th`** | Domain mới mid-2026, chưa đủ độ dày traffic riêng. |
| **2. Domain chính `forgottenhomeapothecary.com` — Tháng thấp** *(Jul Semrush)* | `10,900` | `6,540` clicks @ `$0.65` | **`$4,251 / th`** | `2.5%` | `272` | `$54.00` | **`$14,715 / th`** | Dựa trực tiếp trên mốc `10.9K` visits Semrush. |
| **3. Domain chính `forgottenhomeapothecary.com` — Tháng TB** *(Oct Semrush)* | `14,100` | `8,460` clicks @ `$0.60` | **`$5,076 / th`** | `3.2%` | `451` | `$58.00` | **`$26,170 / th`** | Dựa trực tiếp trên mốc `14.1K` visits Semrush. |
| **4. Domain chính `forgottenhomeapothecary.com` — Tháng đỉnh** *(Sep Semrush)* | `19,500` | `11,700` clicks @ `$0.55` | **`$6,435 / th`** | `3.8%` | `741` | `$64.00` | **`$47,424 / th`** | Dựa trực tiếp trên mốc `19.5K` visits Semrush. |
| **5. Toàn hệ sinh thái đa domain + Affiliate + Amazon/Hachette** *(mốc DB `id=15`)* | `~110,000` *(tổng phễu)* | `66,000` clicks @ `$0.55` *(hoặc hoa hồng aff)* | **`$36,300+ / th`** *(chưa tính hoa hồng aff)* | `3.5%` | `~3,850` | `$62.00` | **`~$238,700 / th`** | Giải thích con số `$180K–$350K/th` trong DB gồm nhiều domain mirror + Digistore24/ClickBank + bán lẻ Hachette/Amazon. |

> **Kết luận mục 1:** Nếu nhìn con số `$180K–$350K/tháng` ở `id=15` rồi tưởng 1 web Google Ads đơn lẻ sẽ kéo về mức đó là **ngộ nhận nghiêm trọng**. Một domain đơn lẻ như `forgottenapothecarybook.com` chỉ là 1 nhánh landing/checkout trong mạng lưới đa kênh của Global Brother SRL.

---

## 2. PHÂN TÍCH KINH TẾ ĐƠN VỊ TRÊN GOOGLE ADS (UNIT ECONOMICS)

### 2.1. Chi Phí Thực Tế Cho Một Cuốn Sách 288 Trang Màu (Self-Fulfilled vs POD)
Trong DB đang ghi `unit_cost_est = $5.80` (đây là mức **in offset số lượng lớn `3,000–5,000+` cuốn** hoặc chi phí in poster/tờ rời, **KHÔNG PHẢI** chi phí in theo đơn POD cho sách 288 trang màu!). Kiểm chứng thực tế năm 2026:
- **In Offset số lượng lớn (nếu ôm tồn kho sẵn tại kho Mỹ):** In sách ~$4.00–$7.00/cuốn (lấy chuẩn giữa **$5.50**) + **USPS Media Mail 2026** cho sách nặng 1.5–2.5 lb (`2 lb = $5.13`, `3 lb = $5.86`, trung bình **`$5.50`**) + hộp/bọc/pick-pack kho (`$1.50`) = **Tổng Landed COGS = `$12.50/đơn`** (nếu ship USPS Ground Advantage nhanh hơn thì lên `$14.50–$16.50`).
- **In POD (Print-on-Demand — Amazon KDP / IngramSpark) cho sách 288 trang màu:**
  - *Amazon KDP Standard Color:* Regular trim (`<= 6.12"×9"`) = **`$8.34`**, Large trim = **`$12.58`**; *Premium Color:* **`$19.72 – $24.04`**.
  - *IngramSpark Standard Color:* **`$9.50 – $14.00+`**.
  - Cộng thêm Media Mail `$5.50` + đóng gói `$1.50` $\rightarrow$ **Landed COGS POD = `$15.34 – $31.04/đơn`** (bán `$37 + $9.99` là **chắc chắn lỗ** khi chạy quảng cáo!).

### 2.2. Bảng Tính Unit Economics Trên Google Search Ads (CPC `$0.80–$1.80`, CVR `1.5%–3.0%`)
Giả định phí cổng thanh toán Stripe/Shopify `2.9% + $0.30`. Với sách thảo dược/chữa bệnh bán qua VSL/direct-response kèm cam kết hoàn tiền 60 ngày (*"keep the book and get refunded"*), **tỷ lệ hoàn/chargeback thực tế là `~8.0%`** (và vì khách giữ sách nên người bán mất trắng cả doanh thu lẫn `$12.50` Landed COGS). Ngược lại, nhóm Chart/Poster PD sạch có tỷ lệ hoàn thấp (`~2.0%–2.5%`).

| Kịch bản sản phẩm | Giá bán + Ship (`Target AOV`) | Landed COGS *(In + Ship + Pack)* | Tỷ lệ hoàn | Phí Stripe | **Lãi gộp trước Ads (`Max CPA`)** | **Biên gộp %** | **Break-even ROAS** | **CAC Best / Mid / Worst** *(trên Google Search)* | **Lãi / Lỗ ròng / đơn ở mức Giữa (Mid)** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **A1. Sách Apothecary 1 cuốn (Offset)** | `$37 + $9.99` (**`$46.99`**) | `$12.50` (`$5.5+$5.5+$1.5`) | `8.0%` | `$1.66` | **`$29.07`** | `61.9%` | **`1.62x`** | `$26.67` / **`$57.78`** / `$120.00` | **`-$28.71` (LỖ NẶNG)** |
| **A2. Sách Apothecary có Bump+OTO (Offset)** | `$37 + $9.99 + OTO` (**`$54.00`**) | `$12.50` | `8.0%` | `$1.87` | **`$35.31`** | `65.4%` | **`1.53x`** | `$26.67` / **`$57.78`** / `$120.00` | **`-$22.46` (VẪN LỖ)** |
| **A3. Sách Apothecary 1 cuốn (POD Màu)** | `$37 + $9.99` (**`$46.99`**) | `$17.50` (`$10.5+$5.5+$1.5`) | `8.0%` | `$1.66` | **`$24.07`** | `51.2%` | **`1.95x`** | `$26.67` / **`$57.78`** / `$120.00` | **`-$33.71` (LỖ CẢ BEST)** |
| **B1. Pivot PD `<1931` Botanical Chart lẻ** | `$39.99 + $4.95` (**`$44.94`**) | `$10.50` (`$4.2+$5.0+$1.3`) | `2.5%` | `$1.60` | **`$31.71`** | `70.6%` | **`1.42x`** | `$9.50` / **`$23.54`** / `$46.00` | **`+$8.17`** *(CPC `$0.38–$1.15`, CVR `2.5–4%`)* |
| **B2. Pivot PD `<1931` Chart + PDF Bump** | `$39.99 + Bump` (**`$52.00`**) | `$10.50` (`$0` cost PDF) | `2.5%` | `$1.81` | **`$38.39`** | `73.8%` | **`1.35x`** | `$9.50` / **`$23.54`** / `$46.00` | **`+$14.85`** *(phải giữ CPC `<$0.95`)* |

> **Giải thích Search vs Shopping trên Google Ads:**
> - **Google Search (`1.5%–3.0%` CVR cho sách chung, CPC `$0.80–$1.80`):** Không thể có lãi với sách `$37–$49`. Để hòa vốn ở `AOV $54` (`Max CPA $35.31`), ở CPC `$1.30` thì CVR buộc phải vượt **`3.68%`** — rất khó đạt với từ khóa lạnh khi người mua lên Amazon mua thẳng sách của Nicole Apelian chỉ ~$20–$35!
> - **Google Shopping (`2.5%–4.5%` CVR kỳ vọng nếu sản phẩm vật lý chuẩn):** Nhưng **Google Merchant Center (GMC)** cấm bán eBook/PDF thuần (lỗi *Misrepresentation*) VÀ quét gắt toàn bộ tiêu đề/mô tả chứa từ *Apothecary Remedies / Antibiotic / Heal / Cure* theo chính sách *Healthcare & Medicines / Unapproved Substances*.
> - **Nếu chạy với tư cách Affiliate ClickBank / Digistore24:** Nhận payout `$25–$45/conversion`, nhưng bị **Google Ads cấm Bridge Page** (trỏ thẳng hoặc qua trang trung gian về `checkout-ds24.com` / `hop.clickbank.net`), đồng thời ở CPC `$1.30` và CVR `2.25%` (`CAC $57.78`), affiliate cũng **lỗ ròng `-$12` đến `-$32/sale`** trên Google Search!

### 2.3. Đối Chiếu Trực Tiếp Với Các Kèo Sạch Chuẩn (Adams Map 1871, #13 Guitar, #15 Escoffier, #16 Periodic Table)
| Chỉ số kinh tế & vận hành | **Apothecary Book (`forgottenapothecarybook`)** | **Pivot PD `<1931` Botanical Chart (`#12`)** | **#1 Adams Map 1871 (`id=1`)** | **#13 Guitar Chart (`id=56`)** | **#15 Escoffier 1907 (`id=10`)** | **#16 Periodic Table (`id=55`)** |
|---|---|---|---|---|---|---|
| **Pháp lý bản quyền** | **Bản quyền hiện đại (2024–2026)** | **PD `<1931`** (1813/1814/1919) | **PD 100%** (1871) | **Clean-room** (Facts) | **PD 100%** (1907) | **Clean-room** (Facts) |
| **Giá bán / Target AOV** | `$37+$9.99` / `$54.00` | `$39.99` / `$52.00` | `$39.99` / **`$58.50`** *(real analytics)* | `$39.99` / `$56.00` | `$34.99` / `$48.00` | `$45.00` / `$58.00` |
| **Landed COGS (In+Ship+Pack)** | `$12.50` *(Offset)* / `$17.50+` *(POD)* | **`$10.50`** *(hộp vuông `21.5"`, `$0` phụ thu USPS)* | **`$13.30`** | **`$12.30`** | **`$11.80`** | **`$12.80`** |
| **Rủi ro Google Ads Policy** | **CỰC CAO** *(Y tế + Bridge Page + Trademark)* | **CAO** *(Bot dễ quét nhầm từ khóa thảo dược)* | **0% — Cực sạch** | **0% — Cực sạch** | **0% — Cực sạch** *(tránh `escoffier.edu`)* | **0% — Cực sạch** *(tránh ảnh Titan Maps/IUPAC)* |
| **Tỷ lệ hoàn dự kiến** | `~8.0%` *(giữ sách)* | `~2.5%` | `~2.0%` | `~2.0%` | `~2.0%` | `~2.0%` |
| **Max CPA (`GP before Ads`)** | `$29.07 – $35.31` | `$38.39` | **`$42.03`** | **`$40.66`** | `$33.55` | **`$42.06`** |
| **Break-even ROAS** | `1.53x – 1.62x` | `1.35x` | **`1.39x`** | **`1.38x`** | `1.43x` | **`1.38x`** |
| **Dải CPC (GKP / DB)** | `$0.80 – $1.80` | `$0.38 – $1.15` | **`$0.22 – $0.95` (GKP thật!)** | `$0.60 – $1.18` | `$0.41 – $1.32` | `$0.97 – $1.25` |
| **Lãi ròng / đơn (mức Giữa)** | **`-$22.46` đến `-$28.71`** | **`+$14.85`** | **`+$27.41`** | **`+$13.27`** | **`+$6.93`** | **`+$7.90`** |

> **Điểm sáng của Adams Map (`id=1`):** Adams Map là kèo **DUY NHẤT** trong DB đã xác thực bằng **GKP thật (`384-322-8893`)** với `~18.4K` lượt tìm/tháng tại Mỹ (`~22.5K` Tier-1), CPC thật chỉ **`$0.22–$0.95`**, và **48 đơn thực tế trên `adamshistory.us` (`AOV $58.50–$72.13`)**, cho **lãi ròng trung bình `+$27.41/đơn`** và **không bao giờ kích hoạt cờ Y tế/Thuốc** trên Google Ads hay GMC!

---

## 3. PHÂN TÍCH KHÁCH QUAN & KHUYẾN NGHỊ GO / NO-GO / PIVOT CHO ANH DŨNG IU

### 3.1. Option A — Clone / Chạy Trực Tiếp `forgottenapothecarybook.com`
- **Ưu điểm:** Phễu đã được kiểm chứng ngoài thị trường (high engagement `07:13` phút, AOV đẩy lên được `$54–$68+` nhờ bundle 2–3 cuốn + OTO), giá vốn thấp nếu tự in offset số lượng cực lớn.
- **Nhược điểm & Điểm mù chết người:**
  1. **Không phải kèo Google Ads:** Traffic của đối thủ đến từ Meta Video Ads, Taboola/Outbrain, và mạng affiliate Digistore24/ClickBank — không phải Google Search/Shopping.
  2. **Đụng bản quyền & thương hiệu:** *The Forgotten Home Apothecary* là sách xuất bản 2024 của Dr. Nicole Apelian / Global Brother SRL (đang bán qua Hachette Book Group & Amazon). Nếu clone nội dung sẽ dính DMCA/khóa Stripe/PayPal; nếu chạy affiliate qua bridge page sẽ bị Google Ads khóa lỗi *Bridge Page / Circumventing Systems*.
  3. **Bẫy hoàn tiền & COD/POD:** POD 288 trang màu tốn `$8.34–$24.04` chỉ riêng tiền in, cộng thêm chính sách giữ sách hoàn tiền 60 ngày khiến mọi đơn hoàn làm mất trắng 100% COGS + ship.
- **KẾT LUẬN OPTION A:** **NO-GO (KHÔNG LÀM).**

### 3.2. Option B — Rebuild Clean-Room Từ Kho PD `<1931` (*Culpeper 1813/1814*, *Sturtevant 1919*, *King's 1898*)
- **Cơ chế Pivot an toàn:** Không in sách chữa bệnh 288 trang. Tách tranh khắc màu thực vật học từ *Culpeper's Complete Herbal & The British Florist* (`1813 Wellcome`, `b22011742_0002`), *Culpeper 1814 Cornell* (`cu31924001353279`), và *Sturtevant's Notes on Edible Plants* (`1919`, `sturtevantsnotes00sturuoft`) hoặc *King's American Dispensatory* (`1898`), dựng lại thành **Bộ Tranh Treo Tường Thực Vật Học Cổ Điển / Bản Đồ Nhận Diện Cây Rừng (`18"×24"` hoặc `20"×28"` đóng hộp vuông `21.5"` $\rightarrow$ `$0` phụ thu USPS)** + **Order Bump Ebook lịch sử PD (`+$12.99`, `$0` cost)**.
- **Ưu điểm:**
  - Bản quyền sạch 100% (`<1931`), **Landed COGS giảm từ `$12.50–$17.50` xuống `$10.50`**, biên gộp trước Ads đạt **`70.6%–73.8%` (`Max CPA $38.39`, Break-even ROAS `1.35x`)**.
  - Có thể chạy được Google Shopping hợp pháp vì SKU chính là **Poster vật lý** (tặng kèm PDF).
- **Nhược điểm & Rào cản còn tồn tại:**
  - **Rủi ro Google Ads Healthcare Policy vẫn là cao nhất trong 9 nhóm Đợt 3:** Cắt bỏ 100% từ khóa *remedy, cure, heal, treat, medicine, antibiotic, pain relief, detox*; tuyệt đối dùng góc **Botanical Wall Art / Historical Culinary & Outdoor Field Identification Chart** + đặt disclaimer *"Historical & botanical identification reference only; not medical advice"*.
  - **Cần kiểm chứng GKP CSV thật trước khi thiết kế:** Hiện tại trong DB (`id=5`), 2 từ khóa PD thật chỉ đạt `150/tháng` tại Mỹ (`culpepers complete herbal = 140`, `edible wild plants chart = 10`). Cần kiểm tra thêm các cụm generic sạch như `botanical wall art poster`, `edible wild plants poster`, `foraging field guide chart`, `culinary herbs wall chart` trên Keyword Planner tài khoản `384-322-8893` trước khi xuống tiền vẽ/in.
- **KẾT LUẬN OPTION B:** **CONDITIONAL PIVOT — CHỈ LÀM Ở ĐỢT 3 SAU KHI TEST XONG ĐỢT 1–2 VÀ ĐÃ CHECK GKP CSV ĐỦ VOLUME.**

### 3.3. Option C — Thứ Tự Ưu Tiên So Với Toàn Bộ Wave 1–3 Trong DB (`1..16`)
Đối chiếu trực tiếp với bảng xếp hạng thực chiến trong [w4_gkp_and_ranking.md](file:///d:/3.%20Drop/dropship-ads-hunter/.agent/audit-bible/w4_gkp_and_ranking.md):

| Đợt triển khai | Nhóm sản phẩm (DB IDs) | Điểm /100 | COGS & Rủi ro Google Ads | Quyết định phân bổ vốn |
|---|---|---:|---|---|
| **Đợt 1 (Chạy ngay)** | **#1 Adams Map 1871 (`id=1, 53`)** · **#2 Clarence Larkin 1918 (`id=2, 14`)** · **#3 Campervan 12V PDF (`id=8, 59`)** · **#4 Woodworking/Coop PDF (`id=3, 18, 45, 60`)** | **84 – 94** | **0% risk Y tế**; #3–#4 **`$0` COGS**, Break-even ROAS `~1.07x`; #1 đã chứng minh GKP thật & 48 đơn thật (`Net +$27.41/đơn`) | **Dồn 80% thời gian & ngân sách test ngay.** |
| **Đợt 2 (Mở rộng số)** | **#5 Budget Binder (`id=19`)** · **#6 CBT Workbooks (`id=4, 65, 66`)** · **#7 Kybalion 1908 (`id=9`)** · **#8 Dog Training (`id=43`)** · **#9 McGuffey (`id=44, 58`)** · **#10 Uriah Smith/Newton (`id=24, 28`)** | **71 – 81** | **100% PDF `$0` COGS** (trừ tùy chọn combo in); không ôm tồn kho, không phụ thu USPS | **Triển khai sau khi Đợt 1 ổn định CPA.** |
| **Đợt 3 (Chart in sạch hơn Herbal)** | **#13 Guitar Chart (`id=56`)** · **#15 Escoffier 1907 (`id=10`)** · **#16 Periodic Table (`id=55`)** · **#14 Anatomy (`id=6, 54`)** | **59 – 66** | Phải tự vẽ/in & đóng hộp vuông `21.5"`, **NHƯNG `#13`, `#15`, `#16` hoàn toàn sạch 100% chính sách Y tế** | **Ưu tiên chạy TRƯỚC `#12 Herbal` trong nhóm Đợt 3** để bảo vệ độ uy tín tài khoản GMC/Google Ads. |
| **Đợt 3 (Cuối danh sách Đợt 3)** | **#12 Pivot PD `<1931` Botanical / Culinary Herbal Chart (`id=5` / pivot từ `id=15, 36`)** | **68** *(trừ điểm thực chiến rủi ro Policy)* | Cần vẽ lại + hộp `21.5"` + kiểm duyệt ngặt từ khóa Y tế + chưa có GKP CSV cụm generic rộng | **Chỉ làm nếu GKP thật xác nhận cụm *Culinary/Botanical Wall Art* đủ cầu (`>= 3,000/tháng` US, CPC `< $0.80`) và chạy trên tài khoản/GMC tách riêng.** |

---

## 4. HÀNH ĐỘNG ĐỀ XUẤT NGAY (NEXT STEPS)
1. **Giữ `id=15` (`forgottenhomeapothecary.com`) & `forgottenapothecarybook.com` trong DB ở trạng thái `Benchmark Tham Chiếu / Cấm Clone Trực Tiếp`** để cảnh báo team tuyệt đối không chạy Google Search/Bridge Page vào các từ khóa thương hiệu của Global Brother SRL.
2. **Không dàn quân làm sách thảo dược 288 trang hay clone VSL y tế.** Dồn toàn lực chạy **#1 Adams Map 1871** (đã có GKP thật & landing page) và **#2–#4 (PDF `$0` cost)** ở Đợt 1.
3. Khi bước sang Đợt 3, **test `#13 Guitar` (`id=56`) và `#15 Escoffier 1907` (`id=10`) trước `#12 Botanical Herbal Chart`**. Nếu vẫn muốn thử `#12`, bắt buộc bỏ cụm *remedy/apothecary/healing* và check GKP thật trên tài khoản `384-322-8893` cho các từ khóa *botanical wall art*, *culinary herbs poster*, *edible wild plants field chart* trước khi sản xuất file in.
