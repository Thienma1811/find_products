# Báo Cáo Kiểm Toán W1: Sản Phẩm, Phễu Bán Hàng, Pháp Nhân Sở Hữu & Bản Quyền (`forgottenapothecarybook.com`)

- **Vai trò:** Worker 1 — Product Funnel, Owner & Copyright Auditor (`TASK-W1-WEB-COPYRIGHT`)
- **Đối tượng kiểm toán chính:** `https://www.forgottenapothecarybook.com/`
- **Đối tượng đối chiếu hệ sinh thái:** `https://forgottenhomeapothecary.com/` · `https://thelostbookofremedies.org/` · USCO / USPTO / CBP / Archive.org
- **Ngày kiểm tra thực tế (Live):** `2026-12-01` / `2026-12-02` (truy xuất trực tiếp HTML, JS config `index.js`, checkout, các trang chính sách pháp lý, RDAP WHOIS, tìm kiếm pháp lý & Archive.org Metadata API).

---

## 1. Tóm Tắt Điều Hành (Executive Verdict)

| Hạng mục kiểm toán | Kết quả xác minh thực tế (Observed) | Mức độ rủi ro / Phán quyết |
|---|---|---|
| **Bản chất `forgottenapothecarybook.com`** | **KHÔNG phải site affiliate hay store clone.** Đây là **phễu DTC chính hãng thứ cấp ("FHA Global Support") do chính nhà xuất bản `GLOBAL BROTHER SRL` (Bucharest, Romania) vận hành trực tiếp**, chạy song song với phễu gốc `forgottenhomeapothecary.com/bfo`. | Đối đầu trực diện chủ sở hữu IP |
| **Nền tảng công nghệ & Tracking** | **Checkout Champ WebBuilder v2** (`app.checkoutchamp.com/webbuilder/v2/...`, `fk-meta`, `campaign=121`, `whitelabelId=10`) sau **Cloudflare + AWS CloudFront**. Gắn **Meta Pixel `725826429670873`** (trùng hệt `forgottenhomeapothecary.com`), `GTM-WP3LJ2RN`, Convert.com AB test (`10017316-10018643`). Có `<meta fk-meta="true" name="robots" content="noindex">` (chặn SEO, 100% chạy Paid Ads). | Không phải Shopify (Trendtrack không X-Ray trực tiếp được) |
| **Cổng thanh toán & Merchant** | **Adyen** (`GPay_GatewayMerchId: "GlobalBrother"`, `GPay_CountryCode: "RO"`), **Apple Pay** (`applePayMerchantName: "Global Brother"`), **PayPal Vault + Venmo** (`PayPal_Merchant: "8YF4HDDXB7XLA"`), **Klarna**, thẻ Visa/Mastercard. | Dấu vết kỹ thuật khẳng định 100% tài khoản merchant Global Brother |
| **Định dạng & Giá Front-End** | **Hybrid Vật lý + Bonus Số**: Sách in màu 288 trang (*Forgotten Home Apothecary: 250 Powerful Remedies at Your Fingertips*) + 4 bonus số (1 bộ video + 3 PDF host trên `askaprepper.com`).<br>• **1 cuốn:** **`$37.00`** (gạch ngang `$173.00`, 78% Off) + **`$9.99` ship** = **`$46.99`**<br>• **2 cuốn:** **`$68.54`** (gạch ngang `$346.00`, 80% Off, **Free Shipping**)<br>• **3 cuốn:** **`$88.23`** (gạch ngang `$519.00`, 83% Off, **Free Shipping**) | Không có Order Bump trước thanh toán; bù lại có **phễu OTO 4 tầng + Downsell + Gói thuê bao năm** |
| **Cấu trúc Upsell (OTO) & Continuity** | Sau khi bấm `BUY NOW` trên `/checkoutsup`, khách đi qua chuỗi 1-click upsell: **OTO1 Library (`$79`) → OTO2 Academy (`$39`) → OTO3 Academy Library (`$68`) / Lost Books Bundle (`$49`) → OTO4 Masterpass (`$57` năm đầu, gia hạn tự động `$96/năm`, tức `$8/tháng`) → Downsell (`$29` gộp cả Library + Lost Books Bundle)**. | Phễu kiếm lợi nhuận từ backend `$29–$96/năm`, bù chi phí quảng cáo FE |
| **Tình trạng Bản quyền & Thương hiệu** | **100% BẢO HỘ BẢN QUYỀN & THƯƠNG HIỆU HIỆN ĐẠI (2024–2026).** Tác giả **Dr. Nicole Apelian** đang còn sống (bảo hộ Life + 70 năm tới thế kỷ 22); bút danh **Claude Davis** là tài sản doanh nghiệp của `GLOBAL BROTHER SRL`. Có đăng ký USCO (`TXu 2-445-163`, `TX0009246277`...), hải quan Mỹ **CBP COP 25-00391**, **USPTO Reg. No. `7,943,781` & `8,065,574`**, và kiện tụng liên bang Mỹ tích cực. | **NO-GO TUYỆT ĐỐI** nếu sao chép nội dung, dùng tên sách, hoặc làm bridge/clone |
| **Khả năng làm sạch `<1931` (Clean-Room PD)** | **CÓ THỂ**, nếu loại bỏ hoàn toàn *Forgotten Home Apothecary* và xây mới từ thư tịch thảo dược **trước năm 1931 (`<=1930`)** trên Archive.org (*Culpeper 1813/1814*, *King's American Dispensatory 1898/1905*, *Sturtevant 1919*). **Cảnh báo:** Cuốn *A Modern Herbal* (Maud Grieve, **1931**) **chưa** hết bản quyền tại Mỹ trong năm 2026 (đến **01/01/2027** mới vào Public Domain Mỹ). | Chỉ triển khai theo hướng **Clean-Room PD <=1930** (poster/chart/field guide) |

---

## 2. Kiểm Tra Trực Tiếp `https://www.forgottenapothecarybook.com/` (Live Technical Audit)

### 2.1. Redirect, Canonical, Meta & Kiến trúc Hạ tầng
- **Redirect Chain:**
  - `https://forgottenapothecarybook.com/` → `301 Moved Permanently` → `https://www.forgottenapothecarybook.com/` (`HTTP 200`, dung lượng HTML `655,360` bytes).
  - `https://www.forgottenapothecarybook.com/` → `HTTP 200` trực tiếp (không redirect).
- **HTTP Headers quan trọng:**
  - `server: cloudflare`, `via: 1.1 ...cloudfront.net (CloudFront)`, `x-cache: Hit from cloudfront`
  - `set-cookie: X-Source=c951e291-0e76-4689-ae24-c20e73af9d75; Path=/`
- **HTML `<title>`, Canonical & Meta Robots:**
  - `<title>The Forgotten Home Apothecary</title>`
  - **Không có thẻ `<link rel="canonical">`** trên trang chủ và checkout.
  - `<meta fk-meta="true" name="robots" content="noindex">` — Trang chủ cố tình đặt `noindex` để ẩn khỏi Google Organic Search, chỉ dùng làm landing page nhận lưu lượng quảng cáo trả phí (Paid Funnel).
  - `/robots.txt` trả `HTTP 200` dạng EU Directive 2019/790 content-signals (`search`, `ai-input`, `ai-train`); `/sitemap.xml` trả `404`.

### 2.2. Nền Tảng Phễu, Tracking Pixels & Script Dấu Vết
Kiểm tra trực tiếp mã nguồn `https://www.forgottenapothecarybook.com/`, `/checkoutsup?products=457:1` và file cấu hình phễu `/index.js?f=...` (`499,896` bytes) xác nhận **100% dùng Checkout Champ WebBuilder v2** (lưu ý: không phải Shopify, cũng không phải WooCommerce hay Funnelish):
- **Checkout Champ Core Config (`funnelJson` trong `/index.js`):**
  - `funnelData.referenceId`: `"c951e291-0e76-4689-ae24-c20e73af9d75"`
  - `funnelData.campaign`: `"121"`, `whitelabelId`: `10`
  - `funnelData.name`: `"FHA Global Support"`, `funnelData.title`: `"The Forgotten Home Apothecary"`
  - CSS/Assets host: `https://assets.imagehub.io/Funnel/assets/styles/8220b4b5-6dd7-4d64-8c84-fd3b523eb2f7/...`, `<a href="https://checkoutchamp.com" title="Powered by CheckoutChamp">`, link builder nội bộ `https://app.checkoutchamp.com/webbuilder/v2/8220b4b5-6dd7-4d64-8c84-fd3b523eb2f7/080c61ab-e42c-4adf-987c-abddff139f53`.
- **Tracking Pixels & Analytics:**
  - **Meta Pixel ID:** **`725826429670873`** (kèm script CAPI transport tự chế `gb_meta_transport_event_id`, `gb_meta_source_url`, `gb_external_id`, `cc_custom_external_id`).
  - **Google Tag Manager:** **`GTM-WP3LJ2RN`**
  - **A/B Testing:** `//cdn-4.convertexperiments.com/v1/js/10017316-10018643.js`
  - **Video Hosting:** Wistia Player (`fast.wistia.net/player.js`) với 4 iframe ID: `9gwa4v7gdg`, `k38ex4l3w0`, `khacrvokjl`, `nzggoyb1vg`.
  - **Cloudflare Web Analytics:** `beacon.min.js` (`token: "a701bc72a2a347d18c2ee7ad60a5a347"`).
  - **Geo-IP Banner:** Gọi `https://ipapi.co/json/` để bật GDPR / CCPA banner theo quốc gia/bang.
- **Dấu vết code từ Romania & Ba Lan (bằng chứng chủ vận hành Đông Âu):**
  - Inline script định dạng ngày badge `todayDate` ép múi giờ **`timeZone: 'Europe/Bucharest'`**.
  - Form checkout `/checkoutsup` sót nhãn tiếng Romania: `placeholder="Cod poștal"` (mã bưu chính) và `placeholder="Apartament / bloc (opțional)"`.
  - Script đếm ngược fallback sót tiếng Ba Lan: `'Zabezpiecz swój egzemplarz, zanim będzie za późno!'`, và link `<a id="fkt-link-298-ca5-a29" ... href="https://www.apotekaria.com/pl/disclaimer/">` ẩn trước link Disclaimer thật.
  - Comment trong JS: `// 🎯 WORKING TABS - Event delegation to bypass Checkout Champ interference`.
  - Module bình luận Facebook giả lập gọi về server nội bộ: `const page = "forgottenhomeapothecary"; const url = "https://selfsufficientprojects.com/fbcomment/fbcomment.php";`.

### 2.3. Kiểm Tra Cơ Chế Thúc Ép Tâm Lý (Urgency & Social Proof Signals)
- **Tồn kho giả lập giảm dần (`bookCount`):** Script cố định khởi tạo `let bookCount=60; const minBooks=28;` và cứ mỗi vài giây tự trừ ngẫu nhiên 3–4 cuốn cho tới khi dừng ở `28` (hiển thị trong bong bóng nổi cố định).
- **LiveViewBadge:** Shadow DOM badge cố định trên màn hình.
- **Đồng hồ đếm ngược giả lập:** Landing page hiển thị `50m 00s` với mã giảm giá **`X24BL44`** ("78% OFF"); checkout `/checkoutsup` đặt lại đồng hồ `t = 302` giây (`05:00`) + exit-intent popup cảnh báo coupon hết hạn khi đóng tab.
- **Ảnh review trên `/checkoutsup`:** Sử dụng ảnh chân dung AI/stock từ `randomuser.me` (`https://randomuser.me/api/portraits/women/45.jpg` cho "Linda M., Highschool Teacher"; `https://randomuser.me/api/portraits/men/22.jpg` cho "Tom H., Wilderness Enthusiast") kết hợp ảnh chụp sách từ CDN Amazon (`https://m.media-amazon.com/images/I/71XerZyOoZL.jpg`, `71cTyoQkNTL._SL1600_.jpg`).

---

## 3. Phân Tích Sản Phẩm, Định Giá & Toàn Bộ Phễu Upsell (Product & Funnel Anatomy)

### 3.1. Sản phẩm lõi & Định dạng (Physical vs PDF vs Bundle)
- **Tên sách:** *The Forgotten Home Apothecary: 250 Powerful Remedies at Your Fingertips* (in 288 trang màu, khổ chữ lớn, ảnh minh họa màu độ phân giải cao; review trên chính trang xác nhận bản bán qua phễu là **bìa mềm mỏng — thin paperback cover**, trong khi các nhà bán lẻ như Books-A-Million có thêm bản bìa cứng).
- **Tác giả được giới thiệu trên trang:** **Dr. Nicole Apelian** (herbalist, biologist, từng tham gia chương trình *Alone* năm 2015 của History Channel).
- **Hình thức giao nhận:** **Hybrid Vật lý + Bonus Số**:
  - Khách nhận sách in vật lý giao tận nhà (cam kết xử lý trong 48h, giao Mỹ 3–5 ngày làm việc, quốc tế 3–10 ngày).
  - Kèm ngay **4 quà tặng số miễn phí** (1 bộ video + 3 sách PDF), trong đó link tải trực tiếp trên trang Thank You (`/ty-FHAsup`, `/typagemainsup`) trỏ thẳng tới file PDF host tại **`https://www.askaprepper.com/...`** (hệ sinh thái cùng chủ).

### 3.2. Bảng Giá Front-End & Chính Sách Ship/Hoàn Tiền (`/checkoutsup?products=457:1`)
Trên `/checkoutsup` **không có checkbox Order Bump**; toàn bộ 4 nút CTA trên trang chủ đều trỏ về `?products=457:1` với **3 gói số lượng**:

| Product ID | Gói sản phẩm trên `/checkoutsup` | Giá gốc gạch ngang | Giá bán FE | Phí ship (`/terms-and-conditions`) | Tổng đơn đầu | Chiết khấu hiển thị |
|---|---|---:|---:|---:|---:|---|
| **`457`** | **1 × Forgotten Home Apothecary Physical + 4 FREE Bonuses** | `$173.00` | **`$37.00`** | **`$9.99`** | **`$46.99`** | 78% Off |
| **`471`** | **2 × Forgotten Home Apothecary Physical + 4 FREE Bonuses** *(Most Popular)* | `$346.00` | **`$68.54`** | **`$0.00` (FREE)** | **`$68.54`** | 80% Off |
| **`473`** | **3 × Forgotten Home Apothecary Physical + 4 FREE Bonuses** *(Best Value)* | `$519.00` | **`$88.23`** | **`$0.00` (FREE)** | **`$88.23`** | 83% Off |

**4 Bonus Số Miễn Phí (xác minh link PDF thật từ `/ty-FHAsup` & `/index.js`):**
1. *Herbal Medicine Videos* (niêm yết giá trị `$49` — FREE)
2. *The Lost Skills of the Great Depression* (niêm yết `$29` — FREE · `askaprepper.com/Wilderness/The Lost Skills Of The Great Depression .pdf`)
3. *Healing Yourself at Home with Household Items* (niêm yết `$29` — FREE · `askaprepper.com/DownloadSurvivalFoods/Healing Yourself at home with Household Items.pdf`)
4. *DIY Projects for a World Without Electricity* (niêm yết `$29` — FREE · `askaprepper.com/ebooks/DIY_Projects_For_A_World-Without-Electricity.pdf`)

**Chính sách hoàn tiền 60 ngày (`/refund-policy` & `/terms-and-conditions`):**
- **Lựa chọn A ("Keep the Book"):** Khách giữ sách vật lý và được hoàn tiền **trừ phí ship & handling** (`$9.99` cho 1 cuốn; bản `forgottenhomeapothecary.com/refund-policy` ghi trừ `$19.98` nếu giữ 2 cuốn, `$29.97` nếu giữ 3 cuốn).
- **Lựa chọn B (Gửi trả sách):** Hoàn 100% gồm cả phí ship ban đầu sau khi gửi trả về kho xử lý tại Mỹ/Canada/Hà Lan/Tây Ban Nha/Anh.

### 3.3. Sơ Đồ Cây Upsell & Downsell Sau Thanh Toán (Truy Xuất Trực Tiếp Từ `/index.js` & Live OTO Pages)
Toàn bộ các trang OTO sau khi khách bấm `BUY NOW` trên `forgottenapothecarybook.com` đã được trích xuất đầy đủ slug và kiểm tra trực tiếp:

| Tầng phễu | URL Slug trên `forgottenapothecarybook.com` | Tên sản phẩm Upsell / Downsell | Định dạng | Giá neo (Anchor) | Giá chào bán thực tế | Ghi chú quan trọng |
|---|---|---|---|---:|---:|---|
| **FE** | `/` (`booksup`) → `/checkoutsup?products=457:1` | *The Forgotten Home Apothecary* (1x / 2x / 3x) + 4 Bonuses | Sách in + 4 bonus số | `$173` / `$346` / `$519` | **`$37.00`** (+`$9.99` ship) / `$68.54` / `$88.23` | Hỗ trợ Apple Pay, GPay, PayPal Vault, Klarna, Card |
| **OTO 1** | `/ups1sup` | *The Forgotten Home Apothecary Library* (14 sách hướng dẫn y học tự nhiên PDF) | Digital PDF Library | `$546.00` (`$39`/cuốn) | **`$79.00`** (~`$5.70`/cuốn) | 1-click charge qua Vault/Adyen |
| **OTO 2** | `/ups2Ysup` hoặc `/ups2Nsup` | *The Lost Remedies Academy* (Khóa video HD + sách *Lost Remedies Academy Guide* + 75 công thức kháng viêm) | Video Course + PDF | `$255.00` (`$99` + guides) | **`$39.00`** (one-time) | Đăng nhập tại `thelostskillsacademy.com/login` |
| **OTO 3A** *(nếu mua OTO2)* | `/tlralYYsup` hoặc `/tlralNYsup` | *The Lost Remedies Academy Library* (14 sách PDF bổ trợ học Academy) | Digital PDF Library | `$546.00` | **`$68.00`** (`$4.80`/cuốn) | Chỉ hiện khi khách đã nhận Academy |
| **OTO 3B** | `/lbbYNsup` hoặc `/lbbNNsup` | *The Lost Books Bundle* (9 sách PDF sinh tồn/tự cung tự cấp) | Digital PDF Bundle | `$351.00` (`$39`/cuốn) | **`$49.00`** (`$5.44`/cuốn) | Nhắm thêm góc survival/food storage |
| **OTO 4** | `/mpYYYsup`, `/mpYYNsup`, `/mpNYYsup`, `/mpNYNsup` | *The Lost Skills University Masterpass* (gồm *Lost Remedies, Wilderness Survival, Amish Way, True Grit, Special Forces Home Defense, No Grid, Food Preservation, Healing Foods, Primitive Skills...*) | **Thuê bao thành viên (Continuity)** | `$39`/khóa | **`$57.00` năm đầu** *(trừ `$39` đã trả)* → **`$96.00/năm`** (`$8/tháng`) | **Bẫy doanh thu định kỳ (Recurring annual subscription `$96/năm`)** |
| **Downsell** | `/upsUDsup` *(khi từ chối cả `$79` Library & `$49` LBB)* | Gói gộp *Forgotten Home Apothecary Library + Lost Books Bundle* | Digital PDF Bundle | `$128.00` (`$79+$49`) | **`$29.00`** (one-time) | Ép chuyển đổi lần cuối trước Thank You |
| **Thank You** | `/ty-FHAsup`, `/typagemainsup`, `/ty-ups1..6` | Trang tải PDF trực tiếp trên `askaprepper.com` & `s3.amazonaws.com/lostbookofremedies.com/...` | PDF Downloads | — | — | Lộ rõ toàn bộ các đầu sách thuộc cùng một nhà Global Brother |

---

## 4. Truy Vết Pháp Nhân Sở Hữu & Quan Hệ Giữa 3 Domain

| Tiêu chí đối chiếu | `https://www.forgottenapothecarybook.com/` | `https://forgottenhomeapothecary.com/` | `https://thelostbookofremedies.org/` |
|---|---|---|---|
| **Vai trò thực tế** | **Phễu Paid-Ads chính hãng thứ cấp ("FHA Global Support")** | **Phễu chính hãng gốc (Leadpages + Digistore24)** | **Trang Review / Bridge Affiliate độc lập** |
| **Đơn vị vận hành** | **GLOBAL BROTHER SRL** (Bucharest, Romania; sáng lập Alexandru-Claudiu Giurgi) | **GLOBAL BROTHER SRL** (`aff=globalbro` trên Digistore24) | Affiliate ẩn danh qua ClickBank (`hop.clickbank.net`) |
| **Ngày đăng ký RDAP** | `2026-02-26T12:27:37Z` (mới lập 2026) | `2024-08-08T14:39:53Z` (lập trước khi phát hành sách 10/2024) | `2026-11-23T09:42:51Z` (vừa tạo 11/2026) |
| **Registrar & Nameservers** | GoDaddy (`146`) · `ELSA.NS.CLOUDFLARE.COM` / `NILE.NS.CLOUDFLARE.COM` *(trùng y hệt domain anh em `selfsufficientprojects.com` lập `2020-05-07`)* | Tucows (`69`) · `NS1.SITEGROUND.NET` / `NS2.SITEGROUND.NET` | NameCheap (`1068`) · `nova.dns-parking.com` / `cosmos.dns-parking.com` (Hostinger) |
| **Redirect đích** | `forgottenapothecarybook.com/` → `301` → `www.forgottenapothecarybook.com/` | `forgottenhomeapothecary.com/` → `301` → `www.forgottenhomeapothecary.com/bfo` | Không redirect; giữ trên `.org` để đẩy nút qua hoplink |
| **Cổng thanh toán** | Checkout Champ + Adyen (`GlobalBrother`, `RO`) + PayPal Vault (`8YF4HDDXB7XLA`) | Digistore24 (`checkout-ds24.com/product/734725/?ds24tr=MBBFHAINTMB&aff=globalbro&cam=3701bookbf1`) | ClickBank Hoplink (`ff00emy10g5awp1z-8nggbujft.hop.clickbank.net/?&tid=staticorg`) → trỏ về trang bán chính thức `lost-bookofherbalremedies.com` |
| **Meta Pixel ID** | **`725826429670873`** | **`725826429670873`** *(trùng 100%)* | Không gắn Meta Pixel (site SEO/review tĩnh) |
| **Email & Địa chỉ liên hệ** | `support@forgottenhomeapothecary.com` (và `support@theplantbook.com` trong Privacy Policy)<br>Địa chỉ trả hàng Mỹ: `2515 Waukegan Rd, PMB 45933, Bannockburn, IL 60015` (*Inbox & More Pack Ship Print* — `Global Brother SRL – Fulfillment`) | `support@forgottenhomeapothecary.com` & `support@theplantbook.com`<br>Mailing: `2515 Waukegan Rd, Bannockburn, IL, 60015` | Không bán trực tiếp; hướng dẫn email hỗ trợ `support@theplantbook.com` hoặc ClickBank `1-800-390-6035` |
| **Giá FE chính** | `$37.00` (+ `$9.99` ship) / 2 cuốn `$68.54` / 3 cuốn `$88.23` | `$27.75` (+ ship) cho 1 cuốn Black Friday Sale / 2 cuốn `$68.54` / 3 cuốn `$88.23` | Quảng bá sách khác cùng hãng (*The Lost Book of Herbal Remedies* — `$37` + `$9.99` ship) |
| **Điều khoản pháp lý & Bút danh** | `/terms-and-conditions` (June 2026): Luật **Romania**, trọng tài **Bucharest, Romania**; công khai **`CLAUDE DAVIS IS A PSEUDONYM`** | `/terms-and-conditions` (May 2024): Luật **Romania**, trọng tài **Bucharest, Romania**; công khai **`CLAUDE DAVIS IS A PSEUDONYM`** | Thông báo affiliate (`rel="nofollow sponsored noopener"`) |

### Bằng chứng không thể chối cãi về mối liên hệ pháp nhân:
1. **Trong `/terms-and-conditions` của `forgottenapothecarybook.com`:** Ghi đích danh *"This website (the 'Site') is owned and operated by **GLOBAL BROTHER SRL**"* và *"governed by and construed in accordance with the laws of the **State of Romania** and any dispute shall be subject to binding arbitration in **Bucharest, Romania**."*
2. **Trong `/privacy-policy` của `forgottenapothecarybook.com`:** Ghi `GLOBAL BROTHER SRL`, email `support@forgottenhomeapothecary.com` và `support@theplantbook.com`, thậm chí còn sót lỗi copy-paste tên miền `forgottenhome-apothecary.com`.
3. **Trong `/index.js` của `forgottenapothecarybook.com`:** Ghi cứng tên merchant **`GlobalBrother`** trên Adyen, **`Global Brother`** trên Apple Pay / Google Pay (`GPay_CountryCode: "RO"`).
4. **Dùng chung Pixel & Hạ tầng:** Cả `forgottenapothecarybook.com` và `forgottenhomeapothecary.com/bfo` đều bắn sự kiện về chung **Meta Pixel `725826429670873`**, gọi chung `selfsufficientprojects.com/fbcomment/fbcomment.php` (đối tác cùng Cloudflare NS `ELSA/NILE` trên GoDaddy) và phát chung file PDF bonus từ `askaprepper.com` (cùng thuộc Global Brother).

---

## 5. Kiểm Toán Bản Quyền, Thương Hiệu (USCO / USPTO / CBP) & Rủi Ro Pháp Lý

### 5.1. Tình trạng tác giả & thời hạn bảo hộ bản quyền hiện đại
- **Dr. Nicole Apelian (Tác giả thực tế):** Sinh học gia, chuyên gia thảo dược và nhân vật truyền hình (*Alone* — History Channel), **là tác giả đang còn sống** (cư trú và hoạt động tại Mỹ, website `nicoleapelian.com`). Theo luật Bản quyền Hoa Kỳ (`17 U.S.C. § 302(a)`), tác phẩm sáng tạo sau năm 1978 của cá nhân được bảo hộ **Suốt đời tác giả + 70 năm (Life + 70)** — tức còn hiệu lực ít nhất tới **thế kỷ 22 (~năm 2120+)**.
- **Claude Davis (Bút danh doanh nghiệp):** Chụp trực tiếp từ `/terms-and-conditions` của chính Global Brother SRL:
  > `CLAUDE DAVIS IS A PSEUDONYM WHICH OUR WRITERS USE TO COMMENT ON ISSUES RELEVANT TO OUR CUSTOMERS AND RECOMMEND PRODUCTS WHICH WE BELIEVE ARE SOLUTIONS TO SERIOUS PROBLEMS, SITUATIONS OR ISSUES.`
  Với tác phẩm bút danh / tác phẩm thuê làm (*work made for hire* / *pseudonymous work*, `17 U.S.C. § 302(c)`), thời hạn bảo hộ tại Mỹ là **95 năm kể từ năm xuất bản hoặc 120 năm kể từ năm sáng tạo**.
- **Năm xuất bản & ISBN xác minh:**
  - *Forgotten Home Apothecary: 250 Powerful Remedies at Your Fingertips* xuất bản lần đầu **Tháng 10/2024** (`ISBN-13: 979-8988024095` Paperback; `979-8991792066` tái bản/in 2025; `978-1970276893` Hardcover) bởi **Global Brother**.
  - *The Lost Book of Herbal Remedies* (Nicole Apelian & Claude Davis) cũng là ấn phẩm hiện đại (~2019–2020+, thuộc Global Brother SRL, liên kết phân phối thương mại với Hachette Book Group).

### 5.2. Hồ sơ Đăng ký USCO, USPTO, Hải quan Mỹ (CBP) & Kiện tụng Liên bang
Tìm kiếm công khai trên hồ sơ liên bang Mỹ (Justia / PacerMonitor / CBP IPR / USPTO) cho thấy **Global Brother SRL là một trong những nhà xuất bản kiện tụng bảo vệ IP gắt gao nhất phân khúc info-book**:
1. **Nhãn hiệu bảo hộ tại USPTO (Global Brother SRL sở hữu):**
   - **USPTO Reg. No. `7,943,781`**: *"Forgotten Home Apothecary Powerful Remedies At Your Fingertips"* (bảo hộ sách điện tử, audiobook, dịch vụ giáo dục, xuất bản & quảng cáo).
   - **USPTO Reg. No. `8,065,574`**: Nhãn hiệu liên quan thuộc hệ sinh thái ấn phẩm của Global Brother SRL.
2. **Đăng ký Bản quyền U.S. Copyright Office (USCO) & Hải quan Mỹ (CBP):**
   - Số lưu giữ Hải quan & Biên phòng Hoa Kỳ (**CBP Recordation No. `COP 25-00391`**) cho *Forgotten Home Apothecary*, cho phép hải quan Mỹ tịch thu bản in lậu/giả mạo nhập khẩu.
   - Các mã đăng ký USCO được Global Brother SRL trích dẫn trong các đơn kiện liên bang: **`TXu 2-445-163`**, **`TXu 2-446-715`**, **`TX 8-996-331`**, **`TX0009246277`**, **`TX0009105852`**.
3. **Lịch sử khởi kiện liên bang Mỹ (Schedule A / Counterfeit Litigations):**
   - Global Brother SRL liên tục nộp đơn kiện vi phạm bản quyền & nhãn hiệu tại Tòa án Quận Liên bang Mỹ (Alabama, Florida, Oklahoma, Delaware), tiêu biểu như *Global Brother SRL v. Brock et al.* (`3:25-cv-0176`, M.D. Ala.), *Global Brother SRL v. Raheem et al.*, và các vụ án `8:24-cv-*`, `8:25-cv-*` truy quét các shop Amazon, Shopify, TikTok Shop, eBay bán sách nhái hoặc dùng tên thương hiệu *Forgotten Home Apothecary*.

> **Kết luận Bản quyền cho `forgottenapothecarybook.com`:**
> **TUYỆT ĐỐI KHÔNG PHẢI PUBLIC DOMAIN (<1931).** Đây là tài sản trí tuệ hiện đại năm 2024–2026 đang được bảo hộ đồng thời bởi Luật Bản quyền (tác giả còn sống + USCO), Nhãn hiệu (USPTO `#7943781`, `#8065574`), Hải quan Mỹ (`COP 25-00391`) và đội ngũ pháp lý chuyên khởi kiện liên bang. Mọi hành vi re-print, dịch/biên tập lại từ sách này, lấy ảnh/mục lục, hoặc chạy quảng cáo dùng thương hiệu `"Forgotten Home Apothecary"` đều có rủi ro bị khóa tài khoản Google Ads/GMC, gỡ DMCA và kiện bồi thường liên bang rất cao.

---

## 6. Đối Chiếu Kho Tài Liệu Thảo Dược Public Domain Đích Thực (`<1931`) Trên Archive.org

Nếu muốn khai thác nhu cầu thị trường thảo dược Mỹ bằng hướng **Clean-Room 100% Sạch Bản Quyền (tự đóng gói từ thư tịch cổ trước 1931 — KHÔNG đụng bất kỳ chữ/ảnh nào của Apelian/Global Brother)**, dưới đây là bảng đối chiếu xác minh trực tiếp qua **Archive.org Metadata API**:

| Tác phẩm cổ điển | Tác giả & Năm mất | Năm xuất bản gốc | Link Archive.org xác minh & Metadata | Tình trạng Public Domain tại Mỹ (Tính tới 12/2026) | Lưu ý triển khai Clean-Room |
|---|---|---|---|---|---|
| ***Culpeper's Complete Herbal*** *(tên gốc 1653: The English Physician)* | **Nicholas Culpeper** (`1616–1654`) | 1653 · Ấn bản **1813** (J. Tregortha, Burslem) · **1814** (R. Evans, London) | • 1813: [b22011742_0002](https://archive.org/details/b22011742_0002) (`date: 1813`)<br>• 1814 Cornell scan: [cu31924001353279](https://archive.org/details/cu31924001353279) *(IA metadata ghi `date: 1900`, ảnh gốc từ bản 1814)* | **100% PUBLIC DOMAIN (<1931)** toàn cầu | Không lấy chú giải hoặc hình vẽ lại của các NXB hiện đại sau 1930; chỉ lấy text & tranh khắc đồng cổ từ bản scan 1813–1814. |
| ***King's American Dispensatory*** *(18th–19th Ed.)* | **John King** (`1813–1893`), **Harvey W. Felter** (`1865–1927`), **John Uri Lloyd** (`1849–1936`) | **1898** (18th Ed.) · **1905** (19th Ed., 2 tập) | • 1898 NLM: [101515929.nlm.nih.gov](https://archive.org/details/101515929.nlm.nih.gov)<br>• 1905 Vol 1: [kingsamericandis01kinguoft](https://archive.org/details/kingsamericandis01kinguoft)<br>• 1905 Vol 2: [kingsamericandis02kinguoft](https://archive.org/details/kingsamericandis02kinguoft) | **100% PUBLIC DOMAIN (<1931)** toàn cầu | Nguồn chuyên khảo thực vật học Mỹ cực đồ sộ (hàng nghìn loài cây Bắc Mỹ, phương pháp cồn thuốc/cao), sạch tuyệt đối bản quyền. |
| ***Sturtevant's Notes on Edible Plants*** | **E. Lewis Sturtevant** (`1842–1898`), biên tập **U.P. Hedrick** | **1919** (Báo cáo thường niên Sở Nông nghiệp New York, J.B. Lyon) | • 1919 UofT scan: [sturtevantsnotes00sturuoft](https://archive.org/details/sturtevantsnotes00sturuoft) *(IA metadata gắn cờ trực tiếp `possible-copyright-status: NOT_IN_COPYRIGHT`)* | **100% PUBLIC DOMAIN (<1931)** toàn cầu | Gần 3.000 loài cây ăn được & dược tính lịch sử; dữ liệu chuẩn để dựng **Wall Chart / Field Guide** cây hoang dã Bắc Mỹ sạch 100%. |
| ***A Modern Herbal*** *(CẢNH BÁO CẠM BẪY 1931)* | **Maud Grieve** (`1858–1941`), giới thiệu C.F. Leyel | **1931** (Jonathan Cape UK / Harcourt Brace US) | • Bản tái bản Dover 1971 trên IA: [modernherbalmedi0001grie](https://archive.org/details/modernherbalmedi0001grie) *(phần phụ lục/index Dover 1971 vẫn có bản quyền riêng)* | **CẨN TRỌNG TẠI MỸ (ĐẾN HẾT 2026):** Đã vào PD tại **Anh/EU** (hết 70 năm sau 1941 = cuối 2011), nhưng tại **Hoa Kỳ** bản 1931 có gia hạn bản quyền nên áp dụng luật **95 năm** — chỉ chính thức vào Public Domain Mỹ vào ngày **01/01/2027**! | **KHÔNG dùng nguồn Maud Grieve 1931 cho sản phẩm bán tại Mỹ trong tháng 12/2026.** Nếu cần phát hành ngay bây giờ, chỉ sử dụng **<=1930** (*Culpeper 1813/1814*, *King's 1898/1905*, *Sturtevant 1919*). Có thể bổ sung Grieve sau ngày **01/01/2027** (nhưng tuyệt đối không copy phần index/bình luận mới của bản Dover 1971). |

---

## 7. Phán Quyết Cuối Cùng Của W1

1. **Về danh tính & mô hình đối thủ:** `https://www.forgottenapothecarybook.com/` là **phễu Checkout Champ trả phí chính hãng do chính `GLOBAL BROTHER SRL` (Romania) vận hành**, chia sẻ chung Meta Pixel (`725826429670873`), cổng thanh toán (`GlobalBrother`), CSKH (`support@forgottenhomeapothecary.com`) và kho trả hàng Mỹ (`2515 Waukegan Rd, Bannockburn, IL 60015`) với `forgottenhomeapothecary.com`. Trong khi đó `thelostbookofremedies.org` là site affiliate ClickBank độc lập mới đăng ký 11/2026.
2. **Về tính hợp pháp bản quyền:** **KHÔNG ĐẠT CHUẨN PUBLIC DOMAIN (<1931).** Sản phẩm là sách thương mại năm **2024–2026** của tác giả đang còn sống (**Dr. Nicole Apelian**) + bút danh doanh nghiệp (**Claude Davis**), được khóa chặt bằng **USCO, USPTO (`#7,943,781`, `#8,065,574`), CBP (`COP 25-00391`)** và kiện tụng liên bang.
3. **Hướng đi an toàn duy nhất nếu khai thác ngách Thảo dược:** Tuyệt đối **NO-GO** với việc sao chép, chạy từ khóa thương hiệu hay dùng chung mô hình *Forgotten Home Apothecary*. Nếu muốn làm ở Đợt 3, bắt buộc đi theo lộ trình **Clean-Room 100%** lấy dữ liệu nguyên bản **trước năm 1931** (*Culpeper 1813/1814*, *King's 1898/1905*, *Sturtevant 1919* — tránh *Maud Grieve 1931* tới hết 31/12/2026), thiết kế mới hoàn toàn thành **Ấn phẩm lịch sử / Botanical Wall Chart hoặc Field Guide** không đưa tuyên bố chữa bệnh y tế.
