# Audit W1: Sản Phẩm, Nền Tảng Công Nghệ & Bản Quyền (<1931)
**Đối tượng kiểm toán:**
1. `https://amazingbibletimeline.com/`
2. `https://biblehistorychart.com/`

**Ngày kiểm tra live:** 01/12/2026 (dữ liệu thu thập trực tiếp từ HTML, Sitemap, WooCommerce/Shopify JSON, giỏ hàng/checkout thực tế, hình ảnh full-size của chart và hồ sơ U.S. Copyright Office / web search).

---

## 1. Tóm Tắt Điều Hành (Executive Verdict)

| Tiêu chí | `amazingbibletimeline.com` | `biblehistorychart.com` |
| :--- | :--- | :--- |
| **Thương hiệu / Pháp nhân** | **Bible Charts and Maps, LLC** (nhóm William & Margaret Agard / Margaret Hunter) | **Really Amazing** (trên Footer & Shopify vendor) / **The Nexan** / **TheBibleTimeline** (trong Terms & Privacy); bán Amazon dưới ASIN `B0BMWW7WWP` (một số trang liệt kê brand **BebeWonder**) |
| **Địa chỉ & Kho vận** | Liên hệ: `PO Box 171053, Austin, TX 78717` · SĐT: `877-966-7300`<br>Kho trả hàng: `Symbia Logistics, 1150 W 115th St, Bolingbrook, IL 60490` | Liên hệ/Trả hàng: `10809 Natches Trace, Austin, TX 78717` · Email: `info@thenexan.com` · SĐT: `(206) 705-3619` *(cùng mã bưu chính Austin TX 78717 với ABT)* |
| **Nền tảng công nghệ (CMS)** | **WordPress 7.1.5 + WooCommerce 11.3.1** + Elementor 4.4.2 + Theme Shoptimizer + Cloudflare | **Shopify** (`thebibletimeline.myshopify.com`) + Theme `Linen & Gold v4 (Claude)` (nền **Dawn 7.0.0**, store theme ID 887) + Cloudflare |
| **Khả năng theo dõi trên Trendtrack** | **KHÔNG hỗ trợ gốc** (Trendtrack chuyên sâu Shopify; không đọc được theme/app/store X-Ray của WooCommerce) | **THEO DÕI ĐƯỢC** (store Shopify thuần, có `myshopify.com`, pixel và cấu trúc chuẩn Shopify — dù có rate-limit `429` khi cào `/products.json` quá nhanh) |
| **Sản phẩm cốt lõi** | Poster lịch sử Kinh Thánh & Thế giới **dạng vòng tròn đồng tâm**, bản chuẩn **37″ × 45″** & bản lớn **51.4″ × 62.5″**, kèm bản tiếng Tây Ban Nha, bản đồ Holy Land & PDF Walkthrough | Poster lịch sử Kinh Thánh & Thế giới **dạng vòng tròn đồng tâm** **45″ × 37″** (114 × 94 cm), **cán màng sẵn** + bản Digital PDF |
| **Chủ đề / Ngách** | **Tôn giáo Cơ Đốc (Christian / Bible Study)** + **Lịch sử thế giới (World History)** + **Homeschool / Sunday School** | **Tôn giáo Cơ Đốc (Christian / Bible Study)** + **Lịch sử thế giới (World History)** + **Homeschool / Sunday School / Quà tặng nhà thờ** |
| **Giá bán lẻ (USD)** | **\$39.95** (chưa cán màng) · **\$54.95** (đã cán màng) · **\$88.95–\$89.95** (bản Premium 51.4″×62.5″) | **\$49.99** (niêm yết, cán màng sẵn) → **\$40.00** (giảm 20% mã `BIBLE20`) · **\$19.99** (bản Digital) |
| **Phí ship Mỹ & Quốc tế** | **US:** `USA Media (1–2 tuần)` **\$9.95** · `USPS Ground Advantage (2–5 ngày)` **\$24.95**<br>**Canada (test):** **\$49.95** | **US:** **Miễn phí (Free US shipping)**<br>**Quốc tế (non-USA):** **\$25.00** (Standard US Mail, 2–3 tuần) |
| **Xuất bản trước 1931 / Không bản quyền?** | **KHÔNG.** Bản gốc vòng tròn là của **Ammon M. McFate** đăng ký **13/06/1931** (`Class I, No. 4448`), còn bản shop đang bán mang **Copyright 2023** (`ISBN 978-0-9761321-2-3`), cập nhật tới năm 2024. | **KHÔNG.** Bản shop đang bán mang **© 2026, Really Amazing**, đã nộp hồ sơ bản quyền U.S. Copyright Office **`Service Request #: 1-11899647391` (`37 CFR §202.3`)**, vẽ lại vector + QR Code + sự kiện tới 2020–2021+. |

---

## 2. Phân Tích Chi Tiết Website #1: `https://amazingbibletimeline.com/`

### 2.1. Danh mục sản phẩm, kích thước, chất liệu, quy cách & giá bán
Kiểm tra trực tiếp tại `/shop/` và toàn bộ 7 trang sản phẩm cho thấy shop có **7 sản phẩm niêm yết** (thực chất xoay quanh 1 sản phẩm chủ lực dạng biểu đồ vòng tròn và 3 sản phẩm phụ/biến thể):

1. **Amazing Bible Timeline Standard Size** (`SKU: ABTSTD1` / `ABTLAM`, [`/product/amazing-bible-timeline-abstd/`](https://amazingbibletimeline.com/product/amazing-bible-timeline-abstd/)), **Standard Size Laminated** (`SKU: ABTLAM1` / `ABTLAM`, [`/product/amazing-bible-timeline-abtlam/`](https://amazingbibletimeline.com/product/amazing-bible-timeline-abtlam/)), và **Study Bundle** (`SKU: ABTSTD` / `ABTLAM` / `ABTLAMBIG`, [`/product/amazing-bible-and-world-history-timeline-with-free-bonuses/`](https://amazingbibletimeline.com/product/amazing-bible-and-world-history-timeline-with-free-bonuses/)):
   - **Kích thước:** Bản chuẩn **37″ × 45″** (~3 ft × 4 ft). Bản Premium **51.4″ × 62.5″** (cao hơn và rộng hơn ~39%, diện tích gần gấp đôi bản chuẩn).
   - **Chất liệu:** In trên **giấy bìa cứng dày (heavy weight card stock)**, không phải giấy poster mỏng; có phủ lớp dầu bóng chống trầy (**Scuff coat varnish**). Tùy chọn cán màng bảo vệ (**Lamination**).
   - **Quy cách đóng gói:** **Cuộn tròn (Rolled for shipping — No bends or creases)**, không gấp nếp; giao bằng **USPS có tracking** (hỗ trợ cả APO, PO Box, Alaska, Hawaii, quốc tế).
   - **Nội dung:** Bố cục **hình tròn kiểu mặt đồng hồ** (Adam ở vị trí 12 giờ / 4004 TCN, Chúa Giê-su ở vị trí 6 giờ chia đôi B.C. và A.D., mỗi lát cắt hình bánh đại diện 1 thế kỷ); hơn **1.000 mục tham chiếu** Kinh Thánh & lịch sử thế giới kèm câu gốc Kinh Thánh, bảng chỉ mục chữ cái (Index), thư mục nguồn (Bibliography) và chú giải màu (Legend) ở các góc dưới.
   - **Giá bán:**
     - Bản chuẩn **không cán màng** (`ABTSTD` / `ABTSTD1`): **\$39.95**
     - Bản chuẩn **đã cán màng** (`ABTLAM` / `ABTLAM1`, cộng thêm \$15 từ mức "giá trị \$50"): **\$54.95**
     - Bản **Premium 51.4″ × 62.5″** (cán màng sẵn): **\$88.95** (trong Study Bundle, `ABTLAMBIG`) hoặc **\$89.95** (trang riêng `Premium Sized Amazing Bible Timeline`, `SKU: ABTLAMBIG1`, [`/product/amazing-bible-timeline-big/`](https://amazingbibletimeline.com/product/amazing-bible-timeline-big/)).
     - Bản **Digital đơn lẻ** (ghi tại `/timeline-faq/`): **\$34.95** (không phí ship).
2. **Amazing Bible Timeline with World History in Spanish** (`SKU: ABTLAMSPA`, [`/product/amazing-bible-timeline-with-world-history-in-spanish/`](https://amazingbibletimeline.com/product/amazing-bible-timeline-with-world-history-in-spanish/)): **\$54.95** (bản tiếng Tây Ban Nha đã cán màng, tặng PDF tiếng Tây Ban Nha trị giá \$45).
3. **Giant Holy Land Map Poster Past and Present** (`SKU: MAPSTD` / `MAPLAM`, [`/product/giant-holy-land-map-poster-past-and-present/`](https://amazingbibletimeline.com/product/giant-holy-land-map-poster-past-and-present/)): Kích thước **22″ × 36″** (ghi trên trang offer), trọng lượng variation `1.2 lbs`. Giá **\$44.95** (không cán màng, giảm từ \$49.95) hoặc **\$54.95** (cán màng, giảm từ \$64.95), tặng kèm Digital Maps trị giá \$25.
4. **Official Amazing Bible Timeline Walkthrough** (`SKU: ABTWALK`, [`/product/official-amazing-bible-timeline-walkthrough/`](https://amazingbibletimeline.com/product/official-amazing-bible-timeline-walkthrough/)): **\$14.95** (giá gốc \$29.95, giảm 50%) — bộ 15 file PDF hướng dẫn học in ra được (9 chuyên đề Cựu Ước, 6 chuyên đề Tân Ước).

### 2.2. Phụ kiện kèm theo (Free Bonuses), Bundle, Upsell & Phí ship thực tế
- **Phụ kiện số tặng kèm (khi mua trực tiếp trên website, không áp dụng khi mua qua Amazon):**
  1. *Zoomable & Searchable Digital Timeline PDF* (site ghi giá trị **\$40.00** trên trang Study Bundle và **\$45.00** trên trang chủ/Standard Size).
  2. *Interactive Digital Holy Land Map PDF* (6 lớp bản đồ Thánh Địa qua các thời kỳ Abraham, Moses, David, Babylon, Christ, hiện đại — ghi giá trị **\$35.00**).
- **Chính sách Bundle & Upsell:**
  - *Option Bump ngay trên trang sản phẩm:* Chọn cán màng **Laminated (+ \$15.00)** được đóng khung như ưu đãi `($50 value only $15!)`.
  - *Multi-unit Bundle:* Trong `/cart/` có rule giảm **\$15 cho sản phẩm thứ 2** (chính sách trên trang sản phẩm ghi mua từ 2 bản trở lên giảm \$15 cho bản thứ 2 và \$5 cho mỗi bản tiếp theo; banner `/cart/` ghi giảm \$15 cho mỗi bản từ thứ 2 tới tối đa 9 bản, áp dụng cả bản tiếng Tây Ban Nha, trừ bản Premium).
  - *Cross-sell / Order Bump:* Site cài plugin `checkout-upsell-and-order-bumps` (v2.2.10, `cuw-offers`); trên `/cart/` hiển thị mục `"You may be interested in…"` đẩy sản phẩm số **Official Amazing Bible Timeline Walkthrough (\$14.95, -50%)**.
- **Phí ship kiểm chứng trực tiếp tại `/checkout/` (`?wc-ajax=update_order_review`):**
  - *Lưu ý đối chiếu quan trọng:* Dù trang `ABTSTD1` có dòng chữ `"Free Shipping"`, thực tế khi thêm `ABTSTD1` (\$39.95) vào giỏ hàng và tính cước tới `Austin, TX 78717` (Mỹ), WooCommerce hiển thị 2 gói ship có tính phí:
    - **USA Media (1–2 tuần):** **\$9.95** (Tổng đơn = **\$49.90**)
    - **USPS Ground Advantage (2–5 ngày):** **\$24.95**
  - Test địa chỉ quốc tế (`Toronto, ON, Canada`): **Canada Priority:** **\$49.95** (Tổng đơn = **\$89.90**, khách tự chịu thuế nhập khẩu/hải quan).
- **Bảo hành / Hoàn trả:** **60-day Money-Back Guarantee** (khách chịu phí gửi trả về `Bible Charts and Maps c/o Symbia Logistics, 1150 W 115th Street, Bolingbrook, IL 60490`; nếu hàng không còn mới bị trừ **20% restocking fee**).

### 2.3. Nền tảng công nghệ & Tương thích Trendtrack
- **Stack phát hiện trực tiếp:**
  - CMS / E-commerce: **WordPress `7.1.5`** + **WooCommerce `11.3.1`** (`<meta name="generator">`).
  - Page Builder & Theme: **Elementor `4.4.2`**, **SiteOrigin Panels**, theme **Shoptimizer** (`commercegurus-commercekit`).
  - CDN / Bảo mật: **Cloudflare** (`Server: cloudflare`, `CF-RAY`). `/wp-json/` và `/wp-json/wc/store/v1/products` đều trả `401 rest_login_required`. `/products.json` trả `404`.
  - Plugin đáng chú ý: `checkout-upsell-and-order-bumps`, `download-manager` (`WordPress Download Manager 3.3.80`), `woocommerce-payments`, `woocommerce-paypal-payments`, `pixelyoursite-pro`, `microsoft-advertising-universal-event-tracking-uet`.
  - Tracking IDs gắn trong HTML: Google Ads `AW-1072567879`, Google Analytics 4 `G-C42WL9R2FB`.
- **Kết luận cho Trendtrack:** Vì là **WooCommerce/WordPress**, **Trendtrack không thể quét/theo dõi** cấu trúc cửa hàng, doanh thu ước tính hay danh sách sản phẩm như Shopify Store Explorer. Muốn đo traffic/ads của đối thủ này phải dùng SimilarWeb/Semrush + Google Ads Transparency / Meta Ad Library thay vì Trendtrack.

---

## 3. Phân Tích Chi Tiết Website #2: `https://biblehistorychart.com/`

### 3.1. Danh mục sản phẩm, kích thước, chất liệu, quy cách & giá bán
Kiểm tra trực tiếp qua HTML trang chủ, `/sitemap_products_1.xml`, `/collections.json`, `/search/suggest.json` và `/cart/add.js` + `/cart.js` cho thấy đây là **store tập trung gần như 1 sản phẩm duy nhất (single-product store)** với ID `8119142514928` (handle `world-history-chart`):

- **Tên sản phẩm:** **`Laminated Bible Timeline Wall Chart, 45 x 37 in`** (Vendor: `Really Amazing`, Type: `Wall Chart`).
- **Thông số kỹ thuật trên trang chủ & FAQ:**
  - **Kích thước:** **45 × 37 inches (114 × 94 cm)** — cỡ lớn treo tường lớp học/phòng khách.
  - **Chất liệu & Hoàn thiện:** **Cán màng 100% tiêu chuẩn (fully laminated as standard)** — chống thấm nước, chống rách, lau sạch được (`wipe-clean`, có thể dán băng keo hoặc chỉ trực tiếp lên mặt bóng).
  - **Đóng gói & Giao hàng:** **Cuộn tròn trong ống bảo vệ (shipped rolled in a protective tube)**; xuất kho từ Mỹ trong 24–48 giờ (`3–7 Business Days` nội địa Mỹ).
  - **Nội dung & Khác biệt thiết kế:**
    - Bao phủ ~6.000 năm từ Sáng Thế đến hiện đại, đặt lịch sử Kinh Thánh song song lịch sử thế giới (Ai Cập, Babylon, Ba Tư, Hy Lạp, La Mã, Trung Hoa, Châu Mỹ), phân chia dòng dõi Shem, Ham, Japheth.
    - **850+ nhân vật & sự kiện** có trích dẫn chương-câu Kinh Thánh và bảng tra cứu Index ở góc dưới trái.
    - Gắn **mã QR `SCAN ME`** ở góc trên trái dẫn tới công cụ bản đồ tương tác miễn phí trên web (`/pages/interactive-bible-timeline` với 208 điểm ghim tương tác, không cần đăng ký email).
    - Bổ sung hệ thống **minh họa vector hiện đại** ở mảng trống bên phải (`Creation`, `Tubal Jubal`, `Flood`, `Tower of Babel`, `Dead Sea Scrolls`, `Piano Invented`, `George Washington`...) và biểu đồ dot-plot **Religion** (`10,000,000` người/chấm).
- **Cấu trúc giá & Biến thể (xác minh trực tiếp qua `/cart/add.js` và `/search/suggest.json`):**
  1. **Variant `Laminated`** (`variant_id: 43506346492144`, SKU: `T1-XNMK-QWAO`, `requires_shipping: true`):
     - Giá niêm yết: **\$49.99** (dữ liệu `compare_at_price_max` ghi **\$64.99**).
     - Giá khuyến mãi đang đẩy trên toàn trang chủ: **\$40.00** (giảm 20% với mã **`BIBLE20`** + thông điệp mùa Giáng sinh `"order by Dec 15 for Christmas"`).
     - Kênh Amazon đối chiếu: chính trang chủ & blog ghi sản phẩm đang bán trên Amazon với **`4.6` sao từ `176` đánh giá** (`ASIN: B0BMWW7WWP`, giá **\$49.99**).
  2. **Variant `Digital`** (`variant_id: 43506346426608`, `requires_shipping: false`):
     - Giá bán: **\$19.99** (`compare_at_price_min: \$29.99`), tải về để tự in hoặc trình chiếu.
  - *(Ghi chú: `/collections.json` báo collection `frontpage` có `products_count: 2`, nhưng sitemap & search chỉ public 1 sản phẩm `world-history-chart` — sản phẩm thứ 2 có thể đã ẩn/ngừng bán).*

### 3.2. Phí ship, Upsell & Pháp nhân đứng sau
- **Phí ship (`/pages/shipping-returns`):**
  - **Mỹ (US):** **Miễn phí hoàn toàn (Free US shipping)**.
  - **Quốc tế (non-USA):** Phí cố định **\$25.00** qua Standard US Mail (2–3 tuần).
- **Upsell / Funnel:** Khác với ABT (bán kèm map & PDF walkthrough), `biblehistorychart.com` tối ưu kiểu **DTC single-SKU conversion** với thanh sticky bar dưới màn hình, nút `Add to cart` gắn sẵn `/discount/BIBLE20?redirect=/cart`, banner `Free US shipping + 20% off`, và 14+ video review/UGC host trực tiếp trên `cdn.shopify.com/videos/...`.
- **Chính sách đổi trả (có sự mâu thuẫn nhẹ giữa 2 trang chính sách):**
  - Trang `/pages/happiness-guarantee`: **60 ngày Happiness Guarantee**, hoàn 100% bất kể mới, đã dùng hay hỏng (`new, used, or broken`).
  - Trang `/policies/refund-policy` và `/pages/shipping-returns`: **30 ngày**, yêu cầu hàng còn mới nguyên bao bì, khách chịu phí ship trả về và phải xin Return Authorization trước qua `info@thenexan.com` hoặc `(206) 705-3619`.
- **Pháp nhân & Dấu vết liên hệ với `amazingbibletimeline.com`:**
  - Footer ghi `© 2026, Really Amazing`.
  - `/policies/terms-of-service` ghi: *"This website is operated by TheBibleTimeline"* và Section 20 ghi thông tin liên hệ: **`The Nexan`**, `info@thenexan.com`, **`10809 Natches Trace`** (Privacy Policy ghi đầy đủ: **`10809 Natches Trace, Austin TX 78717, United States`**), SĐT `(206) 705-3619`, kèm chuỗi `2021-00982926`, `WHAC2C3G`.
  - **Phát hiện quan trọng:** Cả `biblehistorychart.com` (`10809 Natches Trace, Austin TX 78717`) và `amazingbibletimeline.com` (`PO Box 171053, Austin, TX 78717`) đều nằm ở **cùng một khu vực zip code `78717` tại Austin, Texas**, bán cùng sản phẩm poster vòng tròn `45 × 37 in` (dù blog của `biblehistorychart.com` tháng 11/2026 viết đối đầu trực tiếp với `Amazing Bible Timeline` và còn nhầm câu mô tả sản phẩm của chính mình là *"in a conventional layout instead of a circle"* trong khi ảnh chart `chart_full.jpg` thực chất vẫn là hình tròn!).

### 3.3. Nền tảng công nghệ & Tương thích Trendtrack
- **Stack phát hiện trực tiếp:**
  - Nền tảng: **Shopify** thuần (`Shopify.shop = 'thebibletimeline.myshopify.com'`, header `powered-by: Shopify`, hỗ trợ sẵn Shopify UCP/MCP tại `/.well-known/ucp` và `/agents.md`).
  - Theme: **`Linen & Gold v4 (Claude)`** (id `167332249840`, xây trên schema **Dawn `7.0.0`**, `theme_store_id: 887`).
  - Tracking Pixels trong HTML:
    - **2 Meta Pixel:** `895930794758905` và `514286663749725`
    - **Google Tag / Google Ads:** `GT-55NL7WX` và `AW-18552540620`
    - Shopify Web Pixels Manager & Monorail Edge.
  - Rate-limit thực tế: Shopify bật chặn `HTTP 429` (`retry-after: 60`) khá gắt khi gọi liên tục `/products.json` hoặc `/products/world-history-chart`.
- **Kết luận cho Trendtrack:** Vì là **Shopify 100%**, **Trendtrack theo dõi được** (`thebibletimeline.myshopify.com`). *(Lưu ý cho team kỹ thuật: file `trendtrack_engine.py` hiện tại đang chứa profile hardcode cũ/giả lập cho `biblehistorychart.com` với `theme_name: "SHRINE PRO"` và danh sách app `judge/upcart/kaching/triplewhale` — không khớp với theme live thực tế là `Linen & Gold v4 (Claude)` / Dawn 7.0.0).*

---

## 4. Thẩm Định Chủ Đề / Ngách Thị Trường

Cả 2 website **không chỉ bán cho nhóm tôn giáo thuần túy**, mà đánh vào **giao điểm 3 tệp khách hàng trả tiền cao tại Mỹ**:
1. **Cơ Đốc nhân & Nghiên cứu Kinh Thánh (Christian / Bible Study):** Người học Kinh Thánh cá nhân, nhóm học Kinh Thánh phụ nữ (`Women's Bible study`), mục sư (`Pastors`), giáo viên Trường Chúa Nhật (`Sunday school`), quà tặng Giáng Sinh / Phục Sinh / lễ báp-têm / phong chức (`Christmas, Easter, baptism, ordination`).
2. **Giáo dục tại nhà (Homeschooling):** Thị trường homeschool Cơ Đốc tại Mỹ rất lớn; cả 2 site đều nhấn mạnh giá trị *dạy lịch sử Kinh Thánh lồng ghép với lịch sử thế giới* thay vì học tách rời.
3. **Người yêu thích Lịch sử Thế giới & Trực quan hóa dữ liệu:** Nhờ đồng bộ hóa niên đại của Ai Cập cổ đại (Kim tự tháp Giza, Pharaoh Menes/Cheops), Babylon, Ba Tư, Hy Lạp, La Mã, Stonehenge, Trung Hoa (nhà Hạ/Thương/Tần/Hán), Châu Mỹ song song với niên biểu Kinh Thánh.

---

## 5. KIỂM CHỨNG BẢN QUYỀN & MỐC 1931 (CÂU TRẢ LỜI CHO ANH DŨNG IU)

### 5.1. Trả lời dứt khoát
> **Câu hỏi:** *"Sản phẩm trên 2 web này có phải xuất bản trước 1931 và không bị dính bản quyền không?"*
>
> **Kết luận dứt khoát: KHÔNG!**
> 1. **Về thời điểm:** Sản phẩm đang bán trên cả 2 web **KHÔNG phải bản xuất bản trước năm 1931**. Tiền thân của bố cục vòng tròn đồng tâm này mới xuất hiện vào năm **1931** (tức là *trong* năm 1931, không phải trước 1931), còn bản mà 2 website đang bán là **các phiên bản tái biên tập, thiết kế đồ họa và cập nhật hiện đại (2023 và 2026)**.
> 2. **Về bản quyền:** **CÓ DÍNH BẢN QUYỀN CHẶT CHẼ** nếu sao chép thiết kế, file đồ họa, chữ viết, minh họa hoặc thương hiệu của 2 shop này. Tuyệt đối **không được** coi đây là sản phẩm Public Domain để scan/clone bán lại!

### 5.2. Truy vết lịch sử thực tế (Nguồn gốc 1931 → 1970/1975 → 2023/2026)

1. **Tác phẩm gốc năm 1931 — `McFate's World History Chart According to Bible Chronology`:**
   - Theo hồ sơ chính thức của Văn phòng Bản quyền Hoa Kỳ (*Catalog of Copyright Entries*, New Series, Vol. 26, Part 4: *Works of Art*, năm 1931):
     - **Tác giả / Chủ sở hữu:** **Ammon M. McFate** (1874–1962, sống tại Alhambra, California; kiến trúc sư/thợ mộc người Utah có liên hệ cộng đồng LDS).
     - **Tên tác phẩm gốc:** *McFate's world history chart according to bible chronology*.
     - **Ngày đăng ký bản quyền:** **13/06/1931** (`Class I, No. 4448`).
   - **Ý nghĩa pháp lý của mốc 13/06/1931 tại Mỹ (tính tới 01/12/2026):**
     - Theo luật bản quyền Mỹ (Copyright Act 1909 & Sonny Bono Act), chỉ các tác phẩm xuất bản hợp pháp tại Mỹ **từ năm 1930 trở về trước** (tức *trước 1931*) mới hết trọn thời hạn tối đa 95 năm vào ngày 01/01/2026.
     - Tác phẩm xuất bản năm **1931** nếu đã gia hạn ở năm thứ 28 (năm **1958–1959**) thì vẫn còn bản quyền đến hết **31/12/2026** (sang **01/01/2027** mới vào Public Domain). Nếu *không* gia hạn vào năm 1959 thì bản gốc 1931 đã vào Public Domain từ 1959 — tuy nhiên tìm kiếm công khai hiện tại chưa thấy văn bản xác nhận việc có/không gia hạn mã `I 4448` năm 1959, và bản gốc 1931 cũng không phải thứ 2 shop này đang bán.
   - *(Lưu ý nhận diện thị giác)*: Trên chart của `amazingbibletimeline.com` vẫn còn dấu tích rõ ràng của nguồn gốc thế kỷ 20 này: phần lời tựa *"THIS WORLD HISTORY CHART is the Story of Man since the World began..."*, bảng *"RELIGIOUS MEMBERSHIP OF THE WORLD"* có cột **`1925 MEMBERSHIP`** song song `1950` và `2000`, và một số ghi chú lịch sử kiểu *"Early Colonies to America"* (Book of Mormon) mà gia đình Agard từng giải thích công khai trên blog khi khôi phục phim in năm 2000.

2. **Bản quyền hiện đại của `amazingbibletimeline.com` (Bible Charts and Maps, LLC):**
   - Trang `/about-bible-charts-and-maps/` xác nhận: *"Bible Charts and Maps has printed, updated and made careful revisions to the Amazing Bible Timeline with World History **since 1970**"* (và nhiều nguồn ghi Bill & Margaret Agard bắt đầu tái bản/mở rộng từ thập niên 1970, năm 2001 ra mắt bản qua Parker Wentworth Publishing, đầu năm 2017 hoàn thành dự án kiểm chứng sử liệu kéo dài 1 năm với sử gia Harvard).
   - Ảnh full-size thực tế trên website ([`abt-full-new-opt.jpg`](https://amazingbibletimeline.com/wp-content/uploads/2017/09/abt-full-new-opt.jpg)) in trực tiếp dưới tiêu đề:
     > **`Copyright 2023. All Rights Reserved.`**
     > `Published by: Bible Charts and Maps / PO Box 171053 / Austin, TX 78717 / www.AmazingBibleTimeline.com / ISBN 978-0-9761321-2-3 / 877-966-7300`
   - Nội dung trên chart cập nhật tới tận **năm 2024** (ví dụ: `2024 Joe Biden 46th President of the United States`, `2020 COVID-19 Pandemic`, `2017 Donald Trump`, `2001 Sept 11 attacks`).
   - Ngoài ra còn có chính sách `/reprint-permission/` cấm dùng nội dung cho mục đích thương mại nếu không có văn bản chấp thuận.

3. **Bản quyền hiện đại của `biblehistorychart.com` (Really Amazing / The Nexan):**
   - Dù sử dụng cùng cấu trúc vòng tròn đồng tâm 4004 TCN – hiện đại (thậm chí giữ nguyên nhiều chi tiết câu chữ cổ điển như dòng Đại Hồng Thủy Ussher và cả lỗi đánh máy `"according t Ussher's chronology"` / `"The Lehendary Dynasties"` thấy rõ trên [`zoom_1.webp`](https://biblehistorychart.com/cdn/shop/files/zoom_1.webp?v=1793304170&width=1600)), shop này đã **tái thiết kế đồ họa hoàn toàn (derivative & new artistic expression)**:
     - Footer ghi: **`© 2026, Really Amazing`**.
     - Trang `/pages/terms-and-conditions` (Mục 24) tuyên bố rõ hồ sơ nộp lên Văn phòng Bản quyền Hoa Kỳ:
       > **`This work is protected under copyright Service Request #: 1-11899647391 under 37 CFR §202.3 from the USA Copyright Office.`**
     - Tích hợp **tài sản sáng tạo mới**: bộ hàng chục icon vector minh họa hiện đại (`Creation`, `Tubal Jubal`, `Ice Age`, `Stonehenge`, `Pentecost`, `Dead Sea Scrolls`, `Piano Invented`, `George Washington`), biểu đồ chấm tròn `Religion` (`10,000,000`), mã QR `SCAN ME` dẫn về web app 208 mục, và cập nhật sự kiện tới **2020–2021+** (`COVID-19`, `First manned SpaceX mission`, `Launch of Instagram/Twitter`, `YouTube's 10th birthday`).

### 5.3. Phân tách rạch ròi: Public Domain vs. Bản quyền hiện đại của 2 shop

| Nhóm yếu tố | Tình trạng pháp lý | Giải thích cụ thể & Quy tắc sử dụng |
| :--- | :--- | :--- |
| **1. Dữ liệu niên biểu Kinh Thánh cổ điển & sự kiện lịch sử** (VD: Niên đại của Tổng giám mục **James Ussher** năm 1650/1701 — Creation 4004 BC, Flood 2348 BC, tuổi thọ các tộc trưởng Sáng Thế Ký, niên đại các vua & đế chế cổ) | **PUBLIC DOMAIN / Không thuộc độc quyền ai** | Theo luật bản quyền, **sự kiện lịch sử, ngày tháng năm (facts/dates) và văn bản Kinh Thánh KJV (1611/1769)** thuộc phạm vi công cộng, bất kỳ ai cũng có quyền tra cứu và trình bày lại. |
| **2. Niên biểu cổ điển xuất bản trước 1931 thực thụ** (VD: *Adams' Synchronological Chart or Map of History* của **Sebastian Adams, 1871**; *The Histomap* của Sparks **1931** sắp hết hạn 1/1/2027) | **PUBLIC DOMAIN** *(nếu xuất bản <1931)* | Bản gốc in năm **1871** của Sebastian Adams đã hết hạn bản quyền hoàn toàn, có thể scan/phục chế/bán bản tái bản trung thực nếu không sao chép phần lời bình hoặc minh họa mới do các NXB hiện đại (như Master Books) tự viết thêm. |
| **3. Ý tưởng làm biểu đồ hình tròn chia múi thế kỷ** | **Ý tưởng không được bảo hộ, nhưng BỐ CỤC CỤ THỂ thì CÓ** | Luật bản quyền không bảo hộ *ý tưởng* (idea) vẽ dòng thời gian hình tròn, nhưng bảo hộ *cách thể hiện cụ thể* (expression): tỷ lệ vòng cung, cách xếp lớp bảng biểu, bảng phối màu, trật tự khung chữ và đồ họa trang trí. |
| **4. Bản đồ họa, chữ biên tập, cập nhật sau 1931 (1970–2026) trên 2 website** | **BẢN QUYỀN HIỆN ĐẠI (CẤM SAO CHÉP)** | Bao gồm: file thiết kế **Copyright 2023** (`ISBN 978-0-9761321-2-3`) của `amazingbibletimeline.com`, file **© 2026 / Service Request # 1-11899647391** + bộ icon minh họa của `biblehistorychart.com`, toàn bộ mục lịch sử thế kỷ 20–21 (tới 2024), Index biên tập lại, bản đồ Holy Land, PDF Walkthrough và bản dịch tiếng Tây Ban Nha. |
| **5. Thương hiệu, hình ảnh & video quảng cáo trên 2 site** | **BẢO HỘ SỞ HỮU TRÍ TUỆ** | Tên `Amazing Bible Timeline`, `Bible Charts and Maps`, `Really Amazing`, `Bible History Chart`, ảnh chụp phòng khách/gia đình/review Amazon, và 14+ video UGC trên CDN của Shopify đều thuộc quyền sở hữu riêng của shop. |

---

## 6. Kết Luận Hành Động Cho Đội Thẩm Định

1. **Không phải kèo "Public Domain <1931 sẵn file mang đi bán":** Nếu định tải ảnh/PDF của `amazingbibletimeline.com` hoặc `biblehistorychart.com` để in dropship/POD bán lại, rủi ro **DMCA takedown trên Shopify, khóa Merchant Center Google Ads, và kiện bản quyền tại Mỹ (đặc biệt với `biblehistorychart.com` đã có `Service Request # 1-11899647391`) là rất cao**.
2. **Nếu vẫn muốn đánh ngách Bible Timeline Chart không dính bản quyền:**
   - **Hướng A (Thuần <1931):** Dùng các tác phẩm thực sự xuất bản trước 1931 như **Sebastian Adams' Synchronological Chart (1871)** (lưu ý: cần dùng bản scan gốc thế kỷ 19 từ thư viện công/Archive.org, không lấy bản đã chỉnh sửa của Master Books).
   - **Hướng B (Tự tạo tài sản sạch - Clean-room Design):** Lấy dữ liệu niên biểu Ussher (1650/1701) + dữ liệu lịch sử thế giới (facts), **tự thiết kế hoàn toàn layout, typography, icon minh họa và câu chữ biên tập mới** (không trace lại đồ họa hay lỗi chính tả/văn phong của McFate/Agard/Really Amazing).
3. **Lưu ý cho W3/W5 (Google Ads & Trendtrack):**
   - `biblehistorychart.com` là **Shopify thuần (`thebibletimeline.myshopify.com`)**, chạy **Free US Shipping + \$40.00 (giảm 20%)**, cạnh tranh trực tiếp về giá & trải nghiệm so với `amazingbibletimeline.com` (**WordPress/WooCommerce**, giá \$39.95 chưa cán màng + \$9.95 ship US = **\$49.90**, cán màng + ship = **\$64.90**).
   - Vì `amazingbibletimeline.com` dùng WooCommerce, **Trendtrack không đọc được store này**, trong khi `biblehistorychart.com` thì **đọc được**.

---

## 7. Phụ Lục Bằng Chứng URL & Trích Đoạn Đã Kiểm Chứng

- **ABT About (mốc 1970 & Ussher):** `https://amazingbibletimeline.com/about-bible-charts-and-maps/` — *"Bible Charts and Maps has printed, updated and made careful revisions to the Amazing Bible Timeline with World History since 1970 and has over 135,000 satisfied customers around the world."*
- **ABT Contact & Terms (Austin TX 78717 & kho Bolingbrook IL):** `https://amazingbibletimeline.com/timeline-contact/`, `https://amazingbibletimeline.com/terms-and-conditions/`
- **ABT Chart Image (Copyright 2023 & ISBN):** `https://amazingbibletimeline.com/wp-content/uploads/2017/09/abt-full-new-opt.jpg` — *"Copyright 2023. All Rights Reserved. Published by: Bible Charts and Maps / PO Box 171053 / Austin, TX 78717 / ISBN 978-0-9761321-2-3"*
- **ABT Reprint Policy:** `https://amazingbibletimeline.com/reprint-permission/`
- **BHC Terms & Copyright Filing:** `https://biblehistorychart.com/pages/terms-and-conditions` — *"This work is protected under copyright Service Request #: 1-11899647391 under 37 CFR §202.3 from the USA Copyright Office."*
- **BHC Legal Entity / Privacy / Shopify ToS:** `https://biblehistorychart.com/policies/terms-of-service` (*"operated by TheBibleTimeline"*, *"The Nexan / info@thenexan.com / 10809 Natches Trace / (206) 705-3619"*), `https://biblehistorychart.com/policies/privacy-policy` (*"thebibletimeline.myshopify.com"*, *"10809 Natches Trace, Austin TX 78717, United States"*), `https://biblehistorychart.com/pages/shipping-returns` (*"All International (non-USA) orders incur a $25 shipping charge"*)
- **BHC Chart & Close-up:** `https://biblehistorychart.com/cdn/shop/files/chart_full.jpg?v=1793303572&width=2000`, `https://biblehistorychart.com/cdn/shop/files/zoom_1.webp?v=1793304170&width=1600`
- **BHC Agent & UCP Metadata:** `https://biblehistorychart.com/agents.md`, `https://biblehistorychart.com/.well-known/ucp`
- **BHC So sánh đối thủ (06/11/2026):** `https://biblehistorychart.com/blogs/blog/bible-timeline-charts-compared-2026`
- **Hồ sơ bản quyền gốc 1931 (McFate):** U.S. Copyright Office *Catalog of Copyright Entries*, New Series, Vol. 26, Part 4 (1931): *McFate's world history chart according to bible chronology*, Ammon M. McFate (Alhambra, Calif.), registered June 13, 1931, Class I, No. 4448.
