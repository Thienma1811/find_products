# Báo Cáo Kiểm Toán W3: Cạnh Tranh Google Search/Shopping & Rủi Ro Chính Sách Google Ads / GMC Cho Mô Hình `forgottenapothecarybook.com`

- **Sub-Agent:** Worker 3 — Google Ads Policy & Competitor Analyst (`TASK-W3-GADS-POLICY`)
- **Ngày kiểm toán:** 2026-12-01 / 2026-12-02
- **Mục tiêu đối chiếu:** `https://www.forgottenapothecarybook.com/` (so sánh với `https://www.forgottenhomeapothecary.com/bfo`)
- **Nguồn chứng cứ thực tế:**
  1. Truy xuất HTML & checkout trực tiếp từ `https://www.forgottenapothecarybook.com/`, `https://www.forgottenapothecarybook.com/checkoutsup?products=457:1`, `https://www.forgottenapothecarybook.com/terms-and-conditions`, `https://www.forgottenapothecarybook.com/disclaimer`, và `https://www.forgottenhomeapothecary.com/bfo`.
  2. Tài liệu chính sách chính thức từ `support.google.com` (Healthcare and medicines / Unapproved substances, Misrepresentation / Unreliable claims, Destination requirements & Abusing the ad network, Health in personalized advertising, Google Merchant Center Unsupported Shopping Content & Books/GTIN/ISBN, Trademarks).
  3. Tìm kiếm thị trường Mỹ (`search_web`) đối chiếu các kênh phân phối, đối thủ cạnh tranh và hệ sinh thái affiliate trên Google Search, Google Shopping, Amazon, Walmart, Barnes & Noble, Books-A-Million, ThriftBooks, Etsy và TikTok Shop.

---

## 1. Bối Cảnh Cạnh Tranh Trên Google Search & Google Shopping (US)

### 1.1. Xác định bản chất thực thể của `forgottenapothecarybook.com`
Kiểm tra mã nguồn live cho thấy `forgottenapothecarybook.com` **không phải trang web của một affiliate nhỏ lẻ**, mà là **phễu bán hàng trực tiếp (DTC Funnel) thứ cấp** thuộc cùng hạ tầng với trang chính `forgottenhomeapothecary.com`:

| Thuộc tính thực địa | `forgottenapothecarybook.com` (Mục tiêu kiểm toán) | `forgottenhomeapothecary.com/bfo` (Trang gốc) |
| :--- | :--- | :--- |
| **Chủ sở hữu pháp nhân** | **GLOBAL BROTHER SRL** (Bucharest, Romania — ghi rõ trên `/terms-and-conditions`, hiệu lực June 2026) | **GLOBAL BROTHER SRL** (NXB *Global Brother*) |
| **Địa chỉ thư tín Mỹ** | `2515 Waukegan Rd, Bannockburn, IL, 60015` | Cùng hệ sinh thái hỗ trợ |
| **Email CSKH** | `support@forgottenhomeapothecary.com` | `support@forgottenhomeapothecary.com` |
| **Nền tảng Funnel / Checkout** | **Funnelish** (`assets.imagehub.io/Funnel/...`, `fk-meta`) + **CheckoutChamp** (`/checkoutsup?products=457:1`; có lỗi sót tiếng Romania `"Cod poștal"` trong form địa chỉ) | **Leadpages** (`leadpages-serving-domain`) |
| **Tracking Pixels & Tag** | Meta Pixel **`725826429670873`** + GTM **`GTM-WP3LJ2RN`** | Cùng Meta Pixel **`725826429670873`** |
| **Coupon & Ưu đãi giống hệt** | `X24BL44` (`78% OFF`, đồng hồ đếm ngược `50m 00s` / `05:00`) | `X24BL44` (`78% OFF`, đồng hồ đếm ngược `50m 00s`) |
| **Chỉ mục SEO (`robots`)** | `<meta fk-meta="true" name="robots" content="noindex">` (**Chặn Google lập chỉ mục SEO**, 100% phụ thuộc Paid Ads) | `<meta name="robots" content="index, follow">` |

### 1.2. Bản đồ đối thủ theo 4 nhóm từ khoá trên Google Search & Shopping

| Nhóm từ khoá | Ai đang chiếm vị trí / chạy Google Search & Shopping? | Cấu trúc giá & kênh bán observed | Nhận định cạnh tranh cho người mới |
| :--- | :--- | :--- | :--- |
| **`"forgotten apothecary book"`**<br>**`"forgotten home apothecary"`**<br>**`"forgotten apothecary"`** | 1. **Kênh chính hãng Global Brother SRL:** `forgottenhomeapothecary.com` (SEO + Paid), `forgottenapothecarybook.com` (Paid Funnel).<br>2. **Hệ thống Affiliate (ClickBank / Digistore24 / BuyGoods):** Các trang review & bridge domain kiểu `the-forgotten-home-apothecary.com` hưởng hoa hồng từ phễu chính hãng.<br>3. **Nhà bán lẻ lớn & Marketplace (Google Shopping / SERP):** **Walmart** (third-party sellers), **Books-A-Million** (hardcover), **ThriftBooks**, **Amazon** (đôi lúc biến động tồn kho/tên liệt kê do bên thứ 3), **eBay**.<br>4. **Copycat / Dropshipper giá rẻ:** Người bán trên **TikTok Shop** và seller bên thứ 3 bị người mua phản ánh in lậu, mất trang hoặc sai mục lục. | - Phễu chính hãng: **`$37.00`** (gạch ngang `$173.00`, 1 cuốn + 4 bonus số); gói 2 cuốn `$68.54`; gói 3 cuốn `$88.23` (Free Shipping).<br>- ISBN-13 ghi nhận: `979-8988024095` (Paperback), `979-8991792066` / `978-1970276893` (Hardcover/Edition khác). | **Bão hoà & bị kẹp giữa 2 gọng kìm:** (a) Brand owner nắm VSL + upsell funnel + nhận diện Dr. Nicole Apelian (*Alone* TV show); (b) Hàng lậu TikTok Shop / marketplace phá giá. Cạnh tranh từ khoá brand không khả thi nếu không có bản quyền. |
| **`"herbal remedies book"`** *(Từ khoá generic thương mại)* | 1. **Ông lớn bán lẻ & Shopping PLA:** **Amazon**, **Walmart** (vd: *Rosemary Gladstar’s Medicinal Herbs*), **Barnes & Noble**, **ThriftBooks**.<br>2. **Hệ sinh thái Global Brother & đối thủ đồng cấp:** *The Lost Book of Herbal Remedies* (Dr. Nicole Apelian & Claude Davis, bán rộng trên Google Shopping, Mother Earth News Store, BookPal từ `$21.83` sỉ 25+ tới `$25–$40+` lẻ).<br>3. **Tác giả chính thống & Nhà thuốc thảo mộc:** Rosemary Gladstar, Rosalee de la Forêt (*Alchemy of Herbs*), Maria Noël Groves (*Body into Balance*), Wild Roots Apothecary, Remedies Herb Shop.<br>4. **Etsy Sellers:** Bán sổ tay apothecary, bản in/PDF công thức thảo mộc dao động **`$8 – $42 USD`**. | - Sách in chính thống trên Amazon/Walmart/B&N/ThriftBooks: **`$18 – $40+ USD`**.<br>- Etsy (sách/sổ/printable): **`$8 – $42 USD`**. | **Cạnh tranh trực diện với Amazon/Walmart/B&N** trên Google Shopping nếu bán sách thảo mộc chung chung. Tuy nhiên, phân khúc **Ấn phẩm lịch sử / Poster treo tường / Compendium cổ (<1931)** ít bị hàng thuốc thảo mộc hiện đại và ClickBank funnel đè giá hơn nếu chọn đúng góc tiếp cận. |

> **Ghi chú đối chiếu:** Trên `forgottenapothecarybook.com`, thẻ `<meta name="robots" content="noindex">` xác nhận Global Brother SRL dùng domain này chuyên để hứng **paid traffic** (chủ yếu Meta Pixel `725826429670873` + GTM `GTM-WP3LJ2RN`), trong khi `forgottenhomeapothecary.com` gánh phần index SEO và phân phối affiliate.

---

## 2. Kiểm Toán Chuyên Sâu Chính Sách Google Ads & Google Merchant Center (GMC)

Nếu lấy nguyên cấu trúc bán hàng và nội dung copywriting của `forgottenapothecarybook.com` để chạy Google Ads / Google Shopping, tài khoản sẽ đối mặt với **4 tầng chặn chính sách chí mạng** sau:

### 2.1. Healthcare & Medicines / Unapproved Substances & Misleading Health Claims (Tầng nguy hiểm số 1 — Tỷ lệ chết tài khoản cao nhất)

Theo chính sách **Healthcare and medicines (`Unapproved substances`)** và **Misrepresentation (`Unreliable claims`)** của Google Ads:
- **Cấm tuyệt đối:** Quảng bá sản phẩm thảo mộc/thực phẩm bổ sung (kể cả qua trang đích gián tiếp) có nội dung **ngụ ý tương đương thuốc kê đơn**, hoặc **phòng ngừa, điều trị, chữa khỏi bệnh lý cụ thể** (*preventing, curing, or treating a particular disease or ailment*), hoặc đưa ra **"miracle cures"** / số liệu không kiểm chứng.
- **Crawler của Google quét toàn bộ trang đích (landing page), bao gồm cả mục reviews & bảng mô tả:** Với Google Merchant Center, bot tự động thường hiểu nhầm **sách về thảo dược/bệnh lý** thành **sản phẩm thuốc/thực phẩm chức năng chưa được duyệt** (`Healthcare and medicines: Unapproved supplements`), dẫn đến từ chối hàng loạt hoặc khóa tài khoản GMC vì `Misrepresentation`.

**Bằng chứng vi phạm trực tiếp thu thập trên `https://www.forgottenapothecarybook.com/` và `/checkoutsup?products=457:1`:**

| Nhóm vi phạm Google Ads / GMC | Trích dẫn nguyên văn xuất hiện trên trang live | Chính sách Google bị kích hoạt |
| :--- | :--- | :--- |
| **Đặt tên giả lập thuốc kê đơn / kháng sinh** | - *"Amish Amoxicillin – This Remedy Is So Effective..."*<br>- *"Nature's Aspirin – Get Pain Relief Fast Without the Stomach Bleeds"*<br>- *"Amish Ibuprofen – Calms Inflammation and Stiffness Naturally"*<br>- *"Penicillin Soup – Help Fight Off Bacterial Infections Naturally"*<br>- *"Better Than Botox"*, *"Better Than Collagen"*<br>- *"Antibiotic Eye Drops"*, *"Grandma's Antibiotic"* | **Unapproved substances** (Cấm sản phẩm gợi ý tương đương thuốc kê đơn/chất kiểm soát hoặc tên gây nhầm lẫn với dược phẩm). |
| **Cam kết trị bệnh mạn tính & bệnh nặng** | - *"Blood sugar imbalance and **early-stage diabetes**"* (trên trang `/checkoutsup`)<br>- *"High blood pressure"*, *"Protect Them Against High Blood Pressure"*<br>- *"Arterial De-Clogger – Helps Clear Plaque Buildup"*<br>- *"Clot-Dissolving Syrup – Thin the Blood and Lower Your Risk of Dangerous Clots"*<br>- *"Herbal Eyewash for **Cataracts**"*<br>- *"Urinary tract infections (UTIs)"*, *"Kidney Stone-Melting Juice"*, *"ease **asthma**"*, *"Herbal **ED Support**"*, *"Supports Fertility Health"*<br>- *"DIY Radiation Rinse"*, *"Heavy Metal Detoxifier – Helps Remove Mercury, Lead"*<br>- Danh mục tham chiếu học thuật trích cả nghiên cứu *"Breast Cancer"* ở chân trang. | **Unapproved health/disease claims** + **Unreliable claims (Misrepresentation)** + kích hoạt cơ chế hạn chế **Health in Personalized Advertising**. |
| **Số liệu y khoa phóng đại & Review chữa bệnh** | - *"Memory Elixir – **Improves memory by up to 75%**"*<br>- Review khách hàng ngay trên trang & checkout: *"heal my ailments at home"*, *"from injury to natural cures"*, *"make my own medications from natural ingredients"*, *"deal with parasites naturally"*. | **Misrepresentation (Unreliable claims)** — Google đánh giá cả nội dung testimonial trên landing page. |
| **Scarcity giả & Anchor giá ảo (Dark Patterns)** | - *"Last Books Available"*, *"Last 60 books available"*<br>- *"Only Today (MM/DD/YYYY) -- You've Got 78% OFF"*<br>- *"Coupon Number X24BL44 can only be used today"* + đếm ngược `50m 00s` / `02m 45s` / `05:00` + *"expires the moment you close this page"*<br>- Giá gốc gạch ngang `$173.00 -> $37.00` (`78% Off`)<br>- Badge `+10,628 reviews` gắn nhãn *"Amazon Customer"* trên checkout riêng. | **Misrepresentation / Unacceptable Business Practices** (thao túng tính cấp bách giả, giá tham chiếu ảo, lấy review sàn khác đắp lên trang D2C riêng). |

**Hệ luỵ lên PMax & Remarketing (`Health in Personalized Advertising`):**
Ngay cả khi mẫu Search thoát kiểm duyệt ban đầu, từ khoá và trang đích chứa dày đặc bệnh lý (*diabetes, blood pressure, ED, asthma, cataracts*) sẽ bị gắn trạng thái **`Approved (limited)`**. Google Ads **cấm hoàn toàn việc tạo danh sách Remarketing hoặc tín hiệu đối tượng (Audience Signals / Customer Match)** dựa trên hành vi truy cập trang nhạy cảm về sức khỏe, làm tê liệt Performance Max, Demand Gen và Display Retargeting.

---

### 2.2. Bridge Page / Arbitrage / ClickBank Affiliate Policy

| Kịch bản mô hình | Đánh giá kỹ thuật trên Google Ads | Mức độ rủi ro |
| :--- | :--- | :--- |
| **Trường hợp A: Affiliate chạy qua Bridge Page / VSL Presell tới ClickBank / Digistore24** (vd: chạy quảng cáo tới 1 trang bài viết ngắn rồi đẩy link hop sang `forgottenhomeapothecary.com` hoặc ClickBank checkout) | - Vi phạm **Destination Requirements (`Insufficient Original Content`)**: Google phạt nặng các trang trung gian mỏng (thin pre-sell/bridge pages) tồn tại chủ yếu để điều hướng click sang offer affiliate mà không có giá trị độc lập (không công cụ, không bài phân tích chuyên sâu đứng độc lập).<br>- Vi phạm **Abusing the Ad Network**: Nếu nhiều affiliate cùng chạy quảng cáo cho 1 offer giống hệt nhau hoặc tự động redirect qua chuỗi tracking hop.<br>- Nguy cơ nâng cấp thành **Circumventing Systems** hoặc **Unacceptable Business Practices** (tài khoản bị **khóa vĩnh viễn**) nếu dùng trang giả mạo báo chí (*advertorial*), lách từ khóa y tế hoặc che giấu luồng chuyển hướng trước bot Google. | **Cực cao (Gần như chắc chắn bị khóa nếu scale)** |
| **Trường hợp B: Chạy kiểu DTC Funnel như chính `forgottenapothecarybook.com` (Funnelish + CheckoutChamp)** | - **Không bị lỗi Bridge Page affiliate** vì checkout nằm trực tiếp trên cùng domain (`/checkoutsup?products=457:1`).<br>- **Tuy nhiên**, trang đích lại dùng thẻ `noindex`, không có menu điều hướng cửa hàng chuẩn (không có Catalog, About Us minh bạch, Shipping Policy độc lập rõ ràng), kèm lỗi bản địa hóa form (`"Cod poștal"`), đồng hồ đếm ngược giả và tuyên bố chữa bệnh dày đặc → Dễ kích hoạt **Misrepresentation** (đặc biệt trên GMC) và **Unacceptable Business Practices** nếu là tài khoản mới chưa có lịch sử uy tín như Global Brother SRL. | **Cao (Rất dễ rụng tài khoản mới & gần như 100% rụng GMC)** |

---

### 2.3. GMC Google Shopping: Quy Định eBook / PDF & Sản Phẩm Số

Theo chính sách **Unsupported Shopping Content** của Google Merchant Center:
1. **Cấm hoàn toàn eBook / PDF trong Paid Google Shopping Ads:** Google không cho phép quảng cáo sách điện tử, file PDF, EPUB, video tải về trên Google Shopping Ads (chỉ cho phép trên Free Listings ở một số ngữ cảnh nhất định, không cho chạy PLA trả phí).
2. **Bẫy "Lai tạp Physical + Digital Bonuses" (Lỗi chí mạng của mô hình `forgottenapothecarybook.com`):**
   - Dù sản phẩm chính là sách giấy 288 trang, trang `/checkoutsup` quảng bá rầm rộ **"4 FREE Bonuses"**: *Herbal Medicine Videos ($49 FREE)* và 3 cuốn ebook/tài liệu số (*The Lost Skills of the Great Depression*, *Healing Yourself at Home*, *DIY Projects for a World Without Electricity*).
   - Bot Google Merchant Center khi quét tiêu đề/mô tả có chứa từ khóa `Videos`, `PDF`, `Digital`, `Download`, `eBook` sẽ tự động đánh rớt sản phẩm dưới lỗi **`Unsupported shopping content` / `Digital books can't be featured in ads`**, hoặc nghiêm trọng hơn là **`Misrepresentation`** nếu mô tả mập mờ giữa bản cứng và bản tải về.
3. **Bắt buộc ISBN-13 thật (`gtin`) cho sách in:**
   - Sách giấy muốn chạy Shopping bắt buộc phải có `google_product_category = Media > Books > Print Books`, `identifier_exists = true`, và **mã ISBN-13 hợp lệ riêng cho từng định dạng** (Paperback vs Hardcover phải có 2 SKU và 2 ISBN-13 khác nhau). Bỏ trống ISBN hoặc bịa mã giả sẽ bị hạn chế/từ chối hiển thị.

---

### 2.4. Chính Sách Thương Hiệu & Mạo Danh (`Trademarks` & `Impersonation`)

1. **Đấu giá từ khoá (Keyword Bidding):** Google Ads **không cấm** đặt từ khoá `"Forgotten Home Apothecary"` hay `"Nicole Apelian"` trong chiến dịch Search.
2. **Dùng trong mẫu quảng cáo (Ad Text) & Trang đích:**
   - Nếu chủ sở hữu thương hiệu (Global Brother SRL / đại diện pháp lý của Nicole Apelian) nộp đơn khiếu nại Trademark với Google, mọi quảng cáo có chữ `"Forgotten Home Apothecary"` trong Headline/Description của đối thủ sẽ bị chặn ngay lập tức.
   - Ngoại lệ **Reseller Policy** chỉ áp dụng khi bán **đúng ấn phẩm gốc có thật** (hiện rõ giá, nút mua hàng, và tuyên bố rõ mình là nhà bán lẻ/reseller). Nếu Anh Dũng iu bán ấn phẩm khác/PD mà lấy tên giống hoặc dùng hình ảnh/tiểu sử Dr. Nicole Apelian sẽ dính thẳng **Impersonation / Unacceptable Business Practices** (khóa tài khoản không kháng được) + khiếu nại bản quyền DMCA/USPTO.

---

## 3. Đánh Giá Dứt Khoát Cho Anh Dũng Iu: Có Thể Chạy Google Ads Mô Hình Này Với Clean-Room PD (`<1931`) Không?

### 3.1. Kết luận thẳng thắn: **KHÔNG (NO-GO) nếu giữ nguyên mô hình của `forgottenapothecarybook.com`**

Ngay cả khi Anh Dũng iu thay 100% nội dung bên trong thành **tài liệu thảo dược Public Domain (`<1931`, tức xuất bản `≤ 1930` tại thời điểm năm 2026)** để sạch tuyệt đối về mặt bản quyền tác giả, **việc bê nguyên mô hình bán hàng của `forgottenapothecarybook.com` sang Google Ads & Google Shopping vẫn sẽ thất bại (bị từ chối quảng cáo hoặc khóa GMC/Google Ads)** vì 4 lý do cấu trúc:

1. **Chính sách Y tế của Google không miễn trừ cho sách cổ / Public Domain:** Một cuốn sách thảo mộc năm 1898 hay 1920 vẫn bị bot Google Ads & GMC chặn nếu trên landing page/title viết *"Cures Diabetes"*, *"Nature's Aspirin"*, *"Amish Amoxicillin"*, *"Clot-Dissolving Syrup"* hay *"Herbal Eyewash for Cataracts"*. Google đánh giá **tuyên bố trên trang bán hàng**, không cần biết công thức gốc có từ thế kỷ 19.
2. **Dark Patterns & Phễu Funnelish `noindex` chống lại hệ thống chấm điểm Trust của GMC:** Kiểu trang 1 page không menu, đếm ngược giả `50m 00s`, gạch giá ảo `$173 -> $37`, gom review mượn danh từ Amazon là công thức chạy **Meta Ads** (chấp nhận đốt BM/page xoay vòng), **không tương thích với mô hình tài khoản bền vững trên Google Ads & Google Merchant Center**.
3. **Bẫy Digital Bonus:** Kèm "4 Free Video/PDF Bonuses" trên trang sản phẩm sẽ kích hoạt bộ lọc `Unsupported Shopping Content (eBooks/Digital)` của GMC.
4. **Rủi ro từ khoá y tế làm hỏng PMax/Retargeting:** Dính nhãn `Health in Personalized Advertising` khiến chi phí Search/Shopping cao mà không chạy được Remarketing chuẩn.

---

### 3.2. Bộ Điều Chỉnh Bắt Buộc Để Sống Sót & Có Lãi Trên Google Ads Với Tài Nguyên Clean-Room PD (`≤ 1930`)

Để mô hình **Sách / Ấn phẩm Thảo mộc Public Domain (`<1931`)** sống khỏe trên Google Search & Google Shopping (giống cách `amazingbibletimeline.com` chạy Search/Shopping bền vững >1.200 ngày), bắt buộc phải thực hiện **6 chuyển dịch cốt lõi** sau:

| Hạng mục | Mô hình gốc (`forgottenapothecarybook.com`) — **CHẾT trên Google** | Phiên bản Clean-Room PD (`≤ 1930`) — **SỐNG trên Google Ads & GMC** |
| :--- | :--- | :--- |
| **1. Định vị sản phẩm & Nguồn gốc** | Sách công thức tự chữa bệnh thời hiện đại gắn tên *Dr. Nicole Apelian* (`Forgotten Home Apothecary`). | **Ấn phẩm Di sản Lịch sử / Minh họa Thực vật học (`≤ 1930`)**: Ví dụ tuyển tập phục chế đồ họa & văn bản từ Nicholas Culpeper (*Complete Herbal*, thế kỷ 17), Joseph E. Meyer (*The Herbalist*, 1918), hoặc Dược điển cổ Hoa Kỳ (`≤ 1930`). *(Lưu ý mốc thời gian 2026: chỉ dùng tác phẩm xuất bản `≤ 1930`; sách xuất bản năm `1931` như Maud Grieve's A Modern Herbal phải chờ tới 01/01/2027 mới vào US Public Domain).* |
| **2. Ngôn ngữ Landing Page & Tiêu đề (Compliance Copy)** | Dùng từ khóa bệnh lý & thuốc kê đơn (*diabetes, blood pressure, cataracts, Amish Amoxicillin, Painkiller in a Jar, Clot-Dissolving*). | **Tuyệt đối xóa 100% tên bệnh & tên thuốc tây.** Chuyển hoàn toàn sang ngôn ngữ **Lịch sử – Thực vật học – Nghệ thuật in ấn – Trang trí / Tham khảo văn hóa dân gian**:<br>- Dùng: *"Historical Botanical Compendium"*, *"19th-Century Herbal Illustration Guide"*, *"Traditional Plant Folklore & Botanical Prints"*, *"Hardcover Collector's Edition"*.<br>- **Chèn câu miễn trừ ngay đầu mô tả GMC & trang sản phẩm:** *"This is a physical hardcover/paperback historical & botanical reference book (or laminated archival wall chart). No consumable herbs, supplements, or medications are included. Presented for historical and educational interest only."* |
| **3. Cấu trúc SKU & Đáp ứng GMC** | Bán 1 sản phẩm lai `Physical + 4 Free Video/PDF Bonuses` (không ghi ISBN trên trang). | - **100% sản phẩm vật lý trên trang chạy Shopping:** Tách riêng SKU **Hardcover / Paperback / Laminated Botanical Wall Chart** (tương tự pivot wall chart `$40–$50` của ngách Bible Timeline).<br>- **Mua ISBN-13 riêng (Bowker)** gắn đúng trường `gtin` trong GMC Feed, đặt `google_product_category = Media > Books > Print Books` (hoặc `Home & Garden > Decor > Artwork > Posters, Prints, & Visual Artwork` nếu bán Wall Chart), `identifier_exists = true`.<br>- **Xóa toàn bộ chữ `PDF`, `eBook`, `Video Bonus`, `Free Download`** khỏi trang sản phẩm dùng cho Google Shopping. |
| **4. Kiến trúc Storefront (Chống `Misrepresentation`)** | Funnelish 1-page `noindex`, fake timer `50m 00s`, gạch giá `$173 -> $37`, không menu cửa hàng. | - Dùng **Shopify hoặc WooCommerce** chuẩn thương mại điện tử: có menu điều hướng (`Catalog`, `About Us`, `Historical Sources`, `Contact`, `FAQ`), trang chính sách rõ ràng (`Shipping`, `30-Day Returns`, `Privacy`, `Terms`).<br>- Hiển thị **địa chỉ thực, email hỗ trợ đúng domain, số điện thoại liên hệ** đồng bộ 100% với hồ sơ Google Merchant Center.<br>- **Không dùng đồng hồ đếm ngược giả** hay giá gạch ngang ảo `78% Off`. Nếu giảm giá, chỉ giảm hợp lý (vd `$49.99 -> $39.99`) hoặc Free Shipping minh bạch.<br>- **Mở index SEO (`index, follow`)** và xuất bản các bài blog/chuyên khảo thực vật lịch sử để đáp ứng triệt để **Destination Requirements**. |
| **5. Chiến lược Từ khóa & Thương hiệu** | Bị cạnh tranh trực diện bởi brand owner, ClickBank affiliates và hàng nhái TikTok Shop. | - **Cấm** đưa `"Forgotten Home Apothecary"` hoặc `"Nicole Apelian"` vào Ad Text hay Landing Page.<br>- Đấu giá từ khóa **phi thương hiệu có ý định mua quà tặng / sưu tầm / thực vật học**: `"vintage herbalism book"`, `"illustrated botanical herbal book"`, `"culpeper complete herbal hardcover"`, `"medicinal plants wall chart"`, `"antique apothecary prints"`, `"homesteading reference book gift"`. |
| **6. Cấu trúc Chiến dịch Google Ads an toàn** | Bật thẳng PMax + Remarketing sẽ bị chặn `Health in Personalized Advertising`. | - **Giai đoạn 1 (0–60 ngày):** Chỉ chạy **Standard Shopping** (kiểm soát được Search Terms qua Negative Keywords, lọc bỏ các từ `"diabetes"`, `"cancer"`, `"cure"`, `"medicine"`, `"pdf"`, `"free"`) + **Google Search (Exact/Phrase Match)** với cụm từ sách/quà tặng/lịch sử thực vật.<br>- Kiểm tra cột Policy Status để đảm bảo đạt **`Eligible`** sạch, **không bị `Eligible (limited)`** do Health trước khi mở rộng sang PMax hoặc YouTube. |

---

## 4. Tóm Tắt Hành Động Cho Master Integration (W5 / AI Lead)
- **Mức độ rủi ro Google Ads & GMC nếu clone nguyên mẫu `forgottenapothecarybook.com`:** **RẤT CAO (95%+ khả năng bị Disapproved / GMC Misrepresentation / Account Suspension)**.
- **Nguyên nhân cốt lõi:** Vi phạm đồng thời *Unapproved Substances (Prescription Mimics & Disease Claims)*, *Misrepresentation (Dark Patterns & Scrapped Reviews)*, *Unsupported Shopping Content (Digital Bonuses)* và *Health in Personalized Advertising*.
- **Điều kiện để Anh Dũng iu khai thác ngách Thảo mộc PD `<1931` (`≤ 1930`) trên Google Ads:** Bắt buộc **tái định vị từ "Sách tự chữa bệnh" sang "Ấn phẩm Lịch sử Thực vật & Botanical Wall Chart sưu tầm"**, sử dụng **Shopify DTC chuẩn + ISBN-13 riêng**, **xóa sạch từ khóa bệnh lý & bonus số**, và khởi chạy bằng **Standard Shopping + Search sạch** có bộ từ khóa phủ định y tế.
