# Báo Cáo Kiểm Toán W3: Cạnh Tranh Google Ads (Search + Shopping) & Đối Thủ Ngách `amazingbibletimeline.com` & `biblehistorychart.com`

- **Sub-Agent:** #3 — Google Ads & Search/Shopping Competitor Analyst (`TASK-W3`)
- **Ngày thu thập dữ liệu live:** 2026-12-01 (UTC)
- **Nguồn chứng cứ thực tế:**
  1. `harvester.check_google_ads_transparency_live()` & raw `SearchService/SearchCreatives` RPC (`adstransparency.google.com`, lọc thị trường Mỹ `geo=2840`) — dừng ngay khi gặp HTTP `429` ở domain thứ 17 (`usefulcharts.com`).
  2. Live HTML, Sitemap & Tracking Tags trên `amazingbibletimeline.com`, `biblechartsandmaps.com`, `biblehistorychart.com`, `bibletimelinechart.com`.
  3. Đối chiếu dữ liệu thật `gkp_csv` (51 từ khoá GKP 5 nước ở `candidate_id=1`) vs các dòng `estimated` trong `data/hunter_master.db`.
  4. `search_web` đối chiếu Google Shopping, Amazon, Christianbook, Mardel, Etsy, Walmart và các nhà xuất bản Mỹ.

---

## 1. Kết Quả Google Ads Transparency Live (Mỹ — `geo=2840`)

> **Lưu ý giao thức:** Đã sleep 2.2s giữa mỗi lần gọi `harvester.check_google_ads_transparency_live()`. Sau 16 domain thành công, lần gọi thứ 17 (`usefulcharts.com`) trả HTTP `429` (`rate_limited: true`) nên đã **dừng RPC ngay lập tức** và bổ sung phần còn lại bằng `search_web` + DB.

### 1.1. Bảng tổng hợp các domain đã kiểm tra RPC live

| Domain | In Google Ads (US) | Số mẫu Ads Live | Advertiser Name | AR-ID | Định dạng (Formats) | Ghi chú kỹ thuật & Thực địa |
| :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **`amazingbibletimeline.com`** | **CÓ** | **13** | **LuckyBert LLC** | `AR00916924287326093313` | `Search`, `Shopping/Image`, `Video` | Dùng chung tag `AW-1072567879` với `biblechartsandmaps.com`; mẫu Search lâu nhất chạy **1.213 ngày** liên tục. |
| **`biblehistorychart.com`** | **KHÔNG** | **0** | — | — | — | Shopify (`thebibletimeline.myshopify.com`, *Really Amazing*, Austin TX `78717`). Có gắn tag `AW-18552540620` + 2 Meta Pixel (`514286663749725`, `895930794758905`) nhưng hiện **0 ads live trên Google**. |
| `thebibletimeline.myshopify.com` | KHÔNG | 0 | — | — | — | Domain gốc myshopify của `biblehistorychart.com` cũng có 0 ads live. |
| `biblechartsandmaps.com` | KHÔNG | 0 | — | — | — | Trang phụ của LuckyBert LLC (`Bible Charts and Maps`), dùng chung `AW-1072567879` (redirect/dồn traffic ads về `amazingbibletimeline.com`). |
| **`adamsmapofhistory.com`** | **CÓ** | **12** | **E275 LLC** | `AR14305007097568296961` | `Search`, `Shopping/Image`, `Video` | 3 Search + 1 Shopping `itemIds` + 8 Video/PMax (loạt Video mới lên 2026-11-28). |
| **`christianbook.com`** | **CÓ** | **40+** *(chạm ngưỡng page 40)* | **Christianbook, LLC** | `AR16182090694217695233` | `Search`, `Shopping/Image`, `Video` | Nhà bán lẻ Cơ Đốc lớn nhất Mỹ; chạy Shopping mạnh cho Rose Publishing & Adams Chart. |
| **`masterbooks.com`** | **CÓ** | **40+** *(chạm ngưỡng page 40)* | **New Leaf Publishing Group, LLC** | `AR17089616253070344193` | `Search`, `Shopping/Image`, `Video` | NXB phát hành *Adams' Chart of History* & *Big Book of History* (15-ft fold-out). |
| `rose-publishing.com` | KHÔNG | 0 | — | — | — | Thương hiệu cũ; đã bị Hendrickson mua (2017) rồi **Tyndale House** mua lại (2021). |
| `hendricksonrose.com` | KHÔNG | 0 | — | — | — | Không chạy Google Ads trực tiếp dưới domain này. |
| **`tyndale.com`** *(bổ sung)* | **CÓ** | **40+** *(chạm ngưỡng page 40)* | **Ingram Content Group** *(phân phối/quảng cáo)* | `AR01209846039075356673` | `Search`, `Shopping/Image`, `Video` | Kênh phân phối chính của hệ sinh thái Tyndale / Hendrickson / Rose Publishing. |
| **`mardel.com`** *(bổ sung)* | **CÓ** | **40+** *(chạm ngưỡng page 40)* | **Mardel Inc** | `AR08245082253235847169` | `Search`, `Shopping/Image` | Chuỗi bán lẻ Cơ Đốc & Homeschool (cùng tập đoàn Hobby Lobby), bán Rose Publishing. |
| **`ascensionpress.com`** *(bổ sung)* | **CÓ** | **12** | **Ascension Publishing Group, LLC** | `AR13262550940633792513` | `Search`, `Shopping/Image` | Chủ lực *The Great Adventure Bible Timeline* (tệp Công giáo Mỹ). |
| **`answersingenesis.org`** *(bổ sung)* | **CÓ** | **40+** *(chạm ngưỡng page 40)* | **Answers in Genesis, Inc.** | `AR15040998294048210945` | `Search`, `Video` | Hệ sinh thái giáo dục Sáng tạo luận & tài liệu Homeschool Kinh Thánh. |
| **`adamscentury.com`** *(bổ sung)* | **CÓ** | **3** | **EMMIT TUTT** | `AR06453689370175078401` | `Search` | Đối thủ ngách *Adams Time Chart 3.0* chạy Search hẹp. |
| `adamschart.org` | KHÔNG | 0 | — | — | — | Chủ yếu hút SEO miễn phí/PDF/Book ($19–$69), không chạy Google Ads. |
| `garberprintstudio.com` | KHÔNG | 0 | — | — | — | Hút organic/Etsy cho poster Kinh Thánh khổ lớn ($59.95) & PDF ($9.99–$12.99). |
| `bibleworldhistory.com` | KHÔNG | 0 | — | — | — | Trang thông tin cũ (copyright 1999/2010), không chạy quảng cáo. |
| `usefulcharts.com` | *HTTP 429 (chưa lấy RPC)* | — | — | — | — | Dừng RPC theo quy định Zero Hang/429; bán chủ yếu qua D2C ($29–$55), YouTube channel & Etsy. |

### 1.2. Giải phẫu 13 mẫu Google Ads Live của `amazingbibletimeline.com` (`LuckyBert LLC` — `AR00916924287326093313`)

Phân tích raw payload trả về từ `SearchCreatives` cho thấy cấu trúc tài khoản quảng cáo của LuckyBert LLC rất kỷ luật và **chứng minh có lãi dài hạn**:

1. **4 mẫu Google Search (`fmt=1`):**
   - `CR09057813932495863809`: Chạy từ **`2023-07-17` đến `2026-11-30`** (**1.213 ngày liên tục** — hơn 3,3 năm không tắt).
   - `CR09656711198816600065`: Chạy từ `2025-07-15` đến `2026-11-30` (504 ngày).
   - `CR16040924654025572353`: Chạy từ `2025-07-22` đến `2026-11-30` (432 ngày).
   - `CR07601376039792541697`: Chạy từ `2025-07-23` đến `2026-11-30` (431 ngày).
   - **Ý nghĩa:** Một nhà quảng cáo D2C nhỏ không bao giờ nuôi 1 mẫu Search liên tục 1.213 ngày nếu CPA không có lãi ròng.
2. **8 mẫu `Shopping/Image` (`fmt=2`), chia làm 2 nhóm rõ rệt:**
   - **5 mẫu Google Shopping PLA / Merchant Center (`itemIds`):**
     - `itemIds=3729390230720744604` (4 creatives: `CR16893949620512620545` chạy 502 ngày `2025-07-15`→`2026-11-30`; `CR01303044888073338881` chạy 458 ngày; cùng 2 mẫu test mới 10–11/2026 `CR16764946249097936897` & `CR11366827392078184449`).
     - `itemIds=9472725117435243220` (`CR02536804540548644865`, chạy 6 ngày cuối 10/2026).
   - **3 mẫu Display Banner (`simgad` 300×250 & 300×130):**
     - `CR05713070397973331969` (254 ngày, 02–10/2026), `CR08182198211125968897` (235 ngày, 07/2025–03/2026), `CR12652746862562902017` (114 ngày, 10/2025–02/2026).
3. **1 mẫu Video (`fmt=3` — YouTube / PMax / Demand Gen):**
   - `CR00884797261937115137`: Chạy từ `2025-07-15` đến `2026-12-01` (**504 ngày liên tục**).

### 1.3. Phát hiện thực địa quan trọng về 2 đối thủ mục tiêu (Austin, TX `78717`)

Khi kiểm tra trực tiếp HTML và trang chính sách của hai site:
- **`amazingbibletimeline.com`** (WordPress + WooCommerce, Google Ads `AW-1072567879`, GA4 `G-C42WL9R2FB`, GTM `GTM-P6NXB6MP`, **không gắn Meta Pixel trên homepage**):
  - Đơn vị vận hành: **Bible Charts and Maps, LLC / LuckyBert LLC** — địa chỉ **PO Box 171053, Austin, TX 78717**; kho hậu cần qua *Symbia Logistics (Bolingbrook, IL)*. Tuyên bố hoạt động từ 1970 với *"over 135,000 satisfied customers"* và **1.247 URL SEO** (`1.117` bài blog + `130` trang trong sitemap).
- **`biblehistorychart.com`** (và domain mirror **`bibletimelinechart.com`**, trỏ cùng Shopify store `thebibletimeline.myshopify.com`, thương hiệu **"Really Amazing"**, email `info@thenexan.com`):
  - Địa chỉ trên Privacy Policy: **10809 Natches Trace, Austin, TX 78717, United States** *(cùng mã bưu chính Austin `78717`!)*.
  - Đang bán **1 sản phẩm vật lý chủ lực duy nhất** (`45 × 37 in` Laminated Bible Timeline Wall Chart) giá `$49.99` (giảm 20% còn **`$40.00`** với mã `BIBLE20`, Free US Shipping) + bản digital `$19.99`, đồng thời bán trên **Amazon (ASIN `B0BMWW7WWP`, GTIN `860003557877`, 176 đánh giá, 4.6★)** và kéo SEO bằng **491 bài blog** (bao gồm bài so sánh trực diện các đối thủ 2026).

---

## 2. Phân Tích Thị Trường Cạnh Tranh Google Search & Shopping Mỹ

### 2.1. Bức tranh từ khoá mục tiêu (Google Search & Shopping US)

5 từ khoá trọng tâm phản ánh hai tầng ý định tìm kiếm hoàn toàn khác nhau:
1. **Từ khoá brand / bán brand:** `"amazing bible timeline"`, `"bible history chart"`
2. **Từ khoá chung (generic commercial):** `"bible timeline chart"`, `"bible timeline wall chart"`, `"laminated bible timeline"`

Đối chiếu số liệu **GKP thật (`gkp_csv` trong `hunter_master.db` ID=1, tổng 5 nước US+CA+UK+AU)** với **ước tính trong DB (`estimated` ở ID=12 & ID=52)**:

| Từ khoá | Nguồn dữ liệu | Volume / tháng | CPC | Nhận xét cạnh tranh thực tế |
| :--- | :--- | :---: | :---: | :--- |
| `bible timeline chart` *(+ close variants)* | **GKP CSV thật** (5 nước) | **5,400** | **$0.72** | Từ khoá chung volume lớn nhất; Shopping PLA đông đúc (Rose, Christianbook, Amazon, Adams, LuckyBert), nhưng Search CPC còn rất mềm. |
| `old testament timeline chart` | **GKP CSV thật** (5 nước) | **470** | **$2.85** | Nhánh hẹp hơn nhưng CPC cao do nhà xuất bản giáo trình & trường Kinh Thánh bid. |
| `bible timeline chart with world history` | **GKP CSV thật** (5 nước) | **400** | **$1.06** | Rất sát USP của cả `amazingbibletimeline.com` lẫn `biblehistorychart.com` và Adams Chart. |
| `amazing bible timeline chart` | **GKP CSV thật** (5 nước) | **250** | **$1.92** | **CPC cao gấp 2.67 lần từ khoá chung** — dấu hiệu LuckyBert LLC bảo vệ brand quyết liệt + ý định mua thẻ tín dụng rất cao. |
| `bible history timeline chart` | **GKP CSV thật** (5 nước) | **210** | **$0.75** | Biến thể gần của `bible history chart`, CPC thấp. |
| `chronological bible timeline chart` | **GKP CSV thật** (5 nước) | **140** | **$0.83** | Ý định tìm bản đối chiếu niên đại rõ ràng. |
| `bible timeline wall chart` | **GKP CSV thật** (5 nước) | **40** | **$0.53** | Đuôi `wall chart` volume exact thấp nhưng CVR mua bản treo tường rất cao. |
| *DB Estimated: `amazing bible timeline`* | *DB Seed (`estimated`, ID=12)* | *6,600* | *$1.62* | *Số ước tính gộp mở rộng trong DB (cao hơn nhiều so với exact `amazing bible timeline chart` 250 trong GKP CSV).* |
| *DB Estimated: `bible history chart`* | *DB Seed (`estimated`, ID=52)* | *8,100* | *$1.45* | *Số ước tính gộp trong DB; cần kiểm tra lại trực tiếp trên Google Keyword Planner trước khi mở ngân sách.* |

### 2.2. Bảng đối thủ chính trên Google Search / Shopping & Sàn TMĐT Mỹ ($13 – $90+)

| Đối thủ / Kênh | Website / Sàn | Sản phẩm & Quy cách chính | Dải giá bán thực tế (USD) | Trạng thái Google Ads (Search / Shopping) | Lợi thế & Điểm yếu cạnh tranh |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Amazing Bible Timeline** *(LuckyBert LLC)* | `amazingbibletimeline.com` / `biblechartsandmaps.com` (có mặt rải rác eBay, TikTok Shop; **không** phân phối chuẩn trên Christianbook/Amazon) | Biểu đồ **tròn** 37"×45" (Chuẩn) & 51.4"×62.5" (Premium), tặng kèm Digital PDF & Holy Land Map | **$39.95** (thường) · **$54.95** (laminated) · **$88.95–$89.95** (Premium) · Add-on study sheets **$14.95** | **Đang chạy mạnh (13 mẫu live):** 4 Search (1.213 ngày) + 5 Shopping PLA + 3 Display + 1 Video | Dẫn đầu ngách "circular Bible timeline" D2C; yếu ở UX web WordPress cũ và giá lên $54.95–$89.95 khá cao khi có cán màng. |
| **Bible History Chart** *(Really Amazing)* | `biblehistorychart.com` / `bibletimelinechart.com` + **Amazon (`B0BMWW7WWP`)** | Biểu đồ **tròn** 45"×37" **cán màng sẵn (Laminated)** + bản Digital | **$49.99** *(promo **$40.00** mã `BIBLE20` + Free US Ship)* · Digital **$19.99** | **0 mẫu Google Ads live** (`AW-18552540620` gắn sẵn nhưng tắt/chưa chạy); đẩy mạnh **Meta (2 pixels)**, **Amazon (176 reviews 4.6★)** & **491 bài SEO** | Rẻ hơn bản laminated của LuckyBert ($40–$49.99 vs $54.95), có review Amazon bảo chứng; bỏ trống phòng tuyến Google Search/Shopping. |
| **Rose Publishing** *(thuộc Tyndale / Hendrickson)* | Bán qua **Christianbook**, **Amazon**, **Mardel**, **Rainbow Resource**, `tyndale.com` | Poster cán màng 19.5"×26"; Pamphlet 12 trang; Sách xoắn *Rose Book of Bible Charts, Maps & Time Lines* | Wall Chart **$13.89–$16.99** (bản lớn tới **$27.11–$29.99**) · Pamphlet **$2.99–$5.99** · Sách **$19.00–$34.99** | **Rất mạnh trên Shopping & Search** thông qua `christianbook.com` (40+), `mardel.com` (40+), `tyndale.com`/Ingram (40+), Amazon PLA | **Áp lực neo giá thấp nhất** trên dải Google Shopping (`$13–$17`); tuy nhiên khổ 19.5"×26" nhỏ hơn nhiều so với khổ 37"×45". |
| **Adams Chart / Adams Time Chart** *(E275 LLC, Master Books, Emmit Tutt)* | `adamsmapofhistory.com`, `masterbooks.com`, `adamscentury.com`, `adamschart.org`, `thekjvstore.com`, Amazon, Walmart | Biểu đồ gập accordion **23-ft** (1871 Public Domain), bìa cứng hoặc bộ 21 tấm rời | **$33.59–$39.99** (Master Books / Sale) · **$49.99–$59.99** (bìa cứng) · Bundle **$69.99–$179.97** · `adamschart.org` PDF **$19** | **Rất mạnh:** `adamsmapofhistory.com` (**12 mẫu**, E275 LLC), `masterbooks.com` (**40+ mẫu**, New Leaf), `adamscentury.com` (**3 mẫu**) | Tập trung vào **nội dung lịch sử thế giới + Kinh Thánh 6.000 năm** chuẩn Public Domain 1871; cạnh tranh trực tiếp cùng tệp Homeschool & Cơ Đốc $39.99+. |
| **Ascension Press** *(Jeff Cavins)* | `ascensionpress.com`, Amazon, Catholic stores | *The Great Adventure Bible Timeline Chart* (gập nhỏ kẹp Kinh Thánh) & Study Set | **$5.95** (tờ gập lẻ) · **$39.95** (Study Set) | **Đang chạy (12 mẫu live):** Search + Shopping/Image | Chiếm ngách **Công giáo (Catholic)**; ít đụng trực diện vào poster treo tường khổ lớn Tin Lành/Homeschool. |
| **Amazon & Walmart Marketplace** | `amazon.com`, `walmart.com` | Tổng hợp Rose Publishing, Adams Chart, Bible History Chart (`B0BMWW7WWP`), Briston, hàng gia công | **$13.89 – $54.99** | **Luôn phủ kín Shopping PLA** trên mọi từ khoá chung (`bible timeline chart`, `laminated bible timeline`) | Trust & Prime shipping cao, nhưng phần lớn SKU trên Amazon thuộc nhóm nhỏ/sách ($13–$29), thiếu các combo D2C 37"×45" kèm quà số giá $40–$90. |
| **Etsy Sellers** | `etsy.com` | File PDF tự in (digital download) & poster/canvas thủ công | PDF **$2.80–$5.00** · Bản in/vải **$15.00–$50.00+** | **Có mặt ở dải Shopping PLA** cho từ khoá `wall chart` / `poster` / `printable` | Thu hút nhóm săn giá rẻ hoặc tìm chữ `printable` → cần đưa `printable / pdf download / etsy` vào **Negative Keywords** nếu bán hàng vật lý. |
| **Garber Print Studio** | `garberprintstudio.com` | Poster Old Testament khổ cực lớn 54"×36" & vector PDF | Bản in **$59.95** · PDF **$9.99–$12.99** | **0 mẫu Google Ads live** | Đối thủ ngách nhỏ bán thiết kế hiện đại, không đánh paid Google Ads. |
| **UsefulCharts** *(Matt Baker)* | `usefulcharts.com`, Etsy | Poster lịch sử tôn giáo / *Timeline of Biblical Composition* 24"×36" & 32"×48" | **$29.00** (chuẩn) · **$55.00** (lớn) · Etsy **~$26.25** | *(Gặp HTTP 429 khi check RPC; chủ lực là YouTube channel)* | Thiên về góc nhìn học thuật/lịch sử biên soạn Kinh Thánh thay vì niên đại Ussher 6.000 năm. |
| **Apologetics Press** | `apologeticspress.org` | Bộ 3 poster 24"×36" ghép dài ~8 ft + PDF miễn phí | **$15.95** | Không nằm trong nhóm chạy Google Shopping đại trà | Giá rất rẻ ($15.95), phục vụ nhà thờ/nhóm học Kinh Thánh. |

---

## 3. Đánh Giá Định Lượng: Cạnh Tranh Brand vs Generic & Mô Hình Ngân Sách / Doanh Thu

### 3.1. Mức độ cạnh tranh Google Search & Shopping: Không đồng đều giữa từ khoá chung và từ khoá Brand

1. **Từ khoá chung (`bible timeline chart`, `bible timeline wall chart`, `laminated bible timeline`):**
   - **Trên Google Shopping:** **Cạnh tranh TRUNG BÌNH – CAO về mật độ hiển thị** do các ông lớn bán lẻ (**Christianbook**, **Amazon**, **Mardel**, **Walmart**, **Etsy**, **Master Books**) đều đẩy Merchant Center feed vào dải Shopping, tạo ra neo giá thấp **$13.89 – $16.99** (Rose Publishing) bên cạnh phân khúc cao **$39.95 – $54.95** (LuckyBert, Adams). Muốn thắng Shopping ở phân khúc $39–$50, ảnh sản phẩm bắt buộc phải thể hiện rõ **khổ đại 37"×45" / 23-ft, cán màng bóng, kèm quà tặng PDF/kính lúp** để tránh bị so ngang với poster $16.99 cỡ 19.5"×26".
   - **Trên Google Search (Text Ads):** **Cạnh tranh THẤP – TRUNG BÌNH.** Dữ liệu GKP CSV thật cho thấy `bible timeline chart` (5.400/tháng toàn cụm) chỉ có CPC **$0.72**, `bible timeline wall chart` CPC **$0.53**, `bible timeline chart with world history` CPC **$1.06**. Ngoại trừ cụm chuyên biệt `old testament timeline chart` ($2.85), mặt bằng giá thầu Search rất dễ thở so với giá bán $40–$90 (biên lãi gộp ~70–80%).

2. **Từ khoá Brand #1 — `"amazing bible timeline"` (`amazingbibletimeline.com`):**
   - **Mức độ cạnh tranh:** **TRUNG BÌNH, nhưng bị chủ brand giữ chặt.**
   - **Ai đang bid?** Chính **LuckyBert LLC (`AR00916924287326093313`)** đang tự bảo vệ thương hiệu bằng **4 Search + 5 Shopping + 3 Display + 1 Video** (bền bỉ suốt **1.213 ngày**), đẩy CPC thật của `amazing bible timeline chart` lên **$1.92** (cao gấp 2,67 lần từ khoá chung!).
   - **Lý do các nhà bán lẻ lớn ít bid trực diện từ khoá brand này:** Christianbook, Master Books, Mardel và Ascension **không phân phối** sản phẩm *Amazing Bible Timeline* nên không có SKU khớp trực tiếp để chạy Shopping conquesting; đối thủ chính đánh cạnh là `biblehistorychart.com` (dùng SEO so sánh *"Bible History Chart vs Amazing Bible Timeline"*) và broad match từ các nhà bán poster Kinh Thánh khác.

3. **Từ khoá Brand #2 — `"bible history chart"` (`biblehistorychart.com`):**
   - **Mức độ cạnh tranh:** **THẤP ở cấp độ brand trực tiếp, TRUNG BÌNH ở cấp độ ý nghĩa chung.**
   - **Ai đang bid?** **Chính `biblehistorychart.com` đang bỏ trống hoàn toàn (`0` Google Ads live)** dù đã cài tag `AW-18552540620` trên Shopify. Không có nhà quảng cáo nào độc chiếm cụm `"bible history chart"` trên Search; tuy nhiên vì đây là cụm từ mô tả chung (*"biểu đồ lịch sử Kinh Thánh"*), các Merchant Center feed của **Christianbook, Master Books (Adams' Chart of History), Amazon, LuckyBert** có thể khớp tự động trên Google Shopping cho ý định tìm kiếm rộng.

### 3.2. Ước lượng minh bạch dải Ngân sách Google Ads & Doanh thu tháng (Theo Công Thức)

> **Tuyên bố minh bạch dữ liệu:** Các con số dưới đây là **ước lượng phân tích theo công thức** từ các tín hiệu đo được (số lượng/tuổi thọ ads trên Transparency Center, giá bán & biến thể trên site, số lượng review Amazon `B0BMWW7WWP`, kích thước sitemap SEO, dữ liệu GKP CSV thật và khung CVR chuẩn `physical_chart` trong `gads_keyword_client.py` = `2.0% – 3.8%`, nhân hệ số `1.12 – 1.15` khi có ads đang chạy → `2.24% – 4.37%`), **KHÔNG phải số liệu nội bộ từ tài khoản của đối thủ**. Đồng thời đối chiếu thẳng lý do chênh lệch so với các dòng `estimated` trong `data/hunter_master.db`.

#### A. `amazingbibletimeline.com` (LuckyBert LLC / Bible Charts and Maps)

1. **Biến số đầu vào quan sát được:**
   - **Google Ads Live:** 13 mẫu (`4 Search` + `5 Shopping PLA` + `3 Display` + `1 Video`), mẫu Search chính chạy liên tục 1.213 ngày → chắc chắn ROAS Google Ads đạt ngưỡng có lãi bền vững.
   - **Giá bán & AOV ước lượng:** `$39.95` (thường) / `$54.95` (laminated) / `$88.95–$89.95` (Premium) + add-on PDF/worksheets `$14.95` + combo giảm `$15` bản thứ 2 → **AOV hợp lý = `$52 – $62` (trung vị `$56`)**.
   - **Cơ cấu chi phí đơn vị ước lượng:** In khổ 37"×45" + ống giấy + ship nội địa Mỹ ≈ `$12–$15` (non-laminated) hoặc `$17–$22` (laminated) → Biên gộp trước Ads ~`65% – 72%` → **ROAS hoà vốn ~`1.45x`**, **ROAS mục tiêu để duy trì chạy 3,3 năm liên tục = `2.8x – 4.2x`**.
   - **Kênh ngoài Google:** `1.117` bài blog SEO + `130` trang tĩnh, thương hiệu lâu năm (tuyên bố `135.000+` khách hàng từ 1970), có hoạt động TikTok Shop / YouTube; **không thấy Meta Pixel trên homepage**.

2. **Công thức 1 — Ước lượng Ngân sách Google Ads/tháng (`Spend_GAds`):**
   $$\text{Spend}_{\text{GAds}} = \text{Clicks}_{\text{tháng}} \times \text{CPC}_{\text{blended}}$$
   - Với 13 mẫu phủ Search Exact/Phrase + Shopping PLA + Display/Video trong ngách có volume exact brand/niche chính từ vài trăm đến vài nghìn search/tháng (cộng rộng/Display), dải click hợp lý là **`1.500 – 4.500 clicks/tháng`** với CPC bình quân gia quyền **`$0.90 – $1.40`** (Shopping/Display/Video `$0.65–$0.95`; Search `$1.20–$1.92`).
   - **Kịch bản Thận trọng:** `1.500 × $0.90` = **`$1,350/tháng`**
   - **Kịch bản Cơ sở (Base):** `2.800 × $1.15` = **`$3,220/tháng`**
   - **Kịch bản Mở rộng (Peak Q4 / Back-to-School T8–T12):** `4.500 × $1.40` = **`$6,300/tháng`**
   - **Kết luận dải Ngân sách Google Ads:** **`$1,500 – $6,300/tháng`** (trung vị vận hành đều **`~$3,000 – $4,000/tháng`**).

3. **Công thức 2 — Ước lượng Tổng Doanh thu/tháng (`Rev_Total`):**
   $$\text{Rev}_{\text{Total}} = (\text{Spend}_{\text{GAds}} \times \text{ROAS}_{\text{GAds}}) + (\text{Traffic}_{\text{SEO/Direct/Social}} \times \text{CVR}_{\text{org}} \times \text{AOV})$$
   - **Phần doanh thu từ Google Ads** (với `ROAS = 2.8x – 4.2x`):
     - Thận trọng: `$1,350 × 3.0 = $4,050/tháng`
     - Cơ sở: `$3,220 × 3.5 = $11,270/tháng`
     - Mở rộng: `$6,300 × 4.0 = $25,200/tháng`
   - **Phần doanh thu từ SEO (1.117 bài blog) + Direct + TikTok Shop/Giới thiệu nhà thờ:**
     - Ước tính `12.000 – 30.000 lượt truy cập tự nhiên & trực tiếp/tháng` × `CVR 1.5% – 2.2%` × `AOV $56`:
     - Thận trọng: `12.000 × 1.5% × $54 = $9,720/tháng`
     - Cơ sở: `20.000 × 1.8% × $56 = $20,160/tháng`
     - Mở rộng (kèm TikTok Shop mùa cao điểm): `30.000 × 2.3% × $60 = $41,400/tháng`
   - **Tổng Doanh thu tháng ước lượng (`amazingbibletimeline.com`):**
     - **Dải phân tích thực tế:** **`$14,000 – $66,000/tháng`** (vùng cơ sở quanh năm **`~$25,000 – $40,000/tháng`**, tương đương ~450–710 đơn/tháng; mùa cao điểm Q4 có thể chạm `$55,000 – $66,000/tháng`).
   - **Đối chiếu với `hunter_master.db` (`id=12`, ghi `$85,000 – $140,000/tháng`):** Số trong DB được đánh dấu `volume_source = 'estimated'` và giả định cả `Meta/TikTok Ads` chạy quy mô lớn cùng volume từ khoá 22.400/tháng. Thực tế kiểm tra cho thấy trang không gắn Meta Pixel và chỉ có 13 mẫu Google Ads (so với 40+ mẫu của Master Books/Christianbook), nên vùng **`$25,000 – $55,000/tháng`** là mức ước lượng thận trọng và sát thực tế hơn.

#### B. `biblehistorychart.com` (+ `bibletimelinechart.com` & Amazon ASIN `B0BMWW7WWP`)

1. **Biến số đầu vào quan sát được:**
   - **Google Ads Live:** **`0` mẫu** (`in_google_ads = False`) → Ngân sách Google Ads hiện tại = **`$0/tháng`**.
   - **Meta Ads:** Có gắn **2 Meta Pixel** (`514286663749725`, `895930794758905`) — ngân sách Meta phụ thuộc vào kiểm chứng trực tiếp từ Meta Ad Library của Sub-Agent W2.
   - **Giá bán & AOV:** `$49.99` (giảm 20% còn `$40.00` bằng mã `BIBLE20`, Free US ship) + digital `$19.99` → **AOV ước lượng = `$44 – $50` (trung vị `$46`)**.
   - **Amazon ASIN `B0BMWW7WWP`:** Đang có **176 đánh giá (4.6★)** hiển thị ngay trên trang chủ.

2. **Công thức 1 — Ước lượng Doanh thu kênh Amazon (`Rev_Amazon`):**
   $$\text{Orders}_{\text{life}} = \frac{\text{Reviews}}{\text{Review\_Rate}}, \quad \text{Rev}_{\text{Amazon/tháng}} = \frac{\text{Orders}_{\text{life}}}{\text{Months}_{\text{active}}} \times \text{Price}_{\text{Amazon}}$$
   - Với tỷ lệ để lại đánh giá chuẩn TMĐT Mỹ **`2% – 5%`**, `176 reviews` tương ứng **`3.520 – 8.800 đơn tích luỹ`**.
   - Giả định ASIN bán trong khoảng **`36 – 48 tháng`** (mã `B0BM...` thường cấp giai đoạn cuối 2022–2023) ở giá niêm yết Amazon `$49.99`:
     - Thận trọng (`3.520 đơn / 48 tháng × $49.99`): **`~$3,665/tháng`** (~73 đơn/tháng)
     - Cơ sở (`5.500 đơn / 42 tháng × $49.99`): **`~$6,545/tháng`** (~131 đơn/tháng)
     - Cao (`8.800 đơn / 36 tháng × $49.99`): **`~$12,220/tháng`** (~244 đơn/tháng)

3. **Công thức 2 — Ước lượng Doanh thu kênh Shopify D2C (`biblehistorychart.com` + `bibletimelinechart.com`):**
   $$\text{Rev}_{\text{Shopify}} = \text{Visits}_{\text{tháng}} \times \text{CVR} \times \text{AOV}$$
   - Với **491 bài blog SEO** và **2 Meta Pixel** (nếu chạy Meta ở mức test/vừa), dải traffic thực tế là **`3.000 – 15.000 visits/tháng`**, áp dụng khung CVR `physical_chart` (`2.0% – 3.5%`) và `AOV $46`:
     - Kịch bản SEO chủ yếu / Meta tối thiểu (`3.000 × 2.0% × $45`): **`$2,700/tháng`**
     - Kịch bản Cơ sở SEO + Meta vừa (`7.000 × 2.6% × $46`): **`$8,372/tháng`**
     - Kịch bản Meta Scale (`15.000 × 3.2% × $48`): **`$23,040/tháng`**

4. **Tổng hợp Ngân sách Ads & Doanh thu ước lượng (`biblehistorychart.com` toàn hệ sinh thái D2C + Amazon):**
   - **Ngân sách Google Ads:** **`$0/tháng`** *(0 mẫu live)*.
   - **Ngân sách Meta Ads (giả định theo mô hình tương quan, chờ W2 đối chiếu Meta Ad Library):** Nếu chi chạy ~30–35% doanh thu Shopify ở kênh Meta → `$0 – $1,500/tháng` (mức thấp/tắt) đến `$3,000 – $7,000/tháng` (nếu W2 thấy nhiều mẫu Meta active).
   - **Tổng Doanh thu tháng ước lượng (`Shopify + Amazon`):**
     - **Dải phân tích thực tế:** **`$6,400 – $35,300/tháng`** (vùng cơ sở **`~$14,000 – $20,000/tháng`**).
   - **Đối chiếu với `hunter_master.db` (`id=52`, ghi `$45,000 – $95,000/tháng`):** Số trong DB cũng là `estimated`, kỳ vọng site đang chạy Google Search/Shopping đều và volume `19.500/tháng`, trong khi dữ liệu live cho thấy **Google Ads đang = 0 mẫu** và tổng review Amazon mới đạt **176 lượt**. Do đó vùng **`$12,000 – $25,000/tháng`** (trừ khi W2 phát hiện Meta Ads đang scale rất mạnh) là sát chứng cứ thực địa nhất.

---

## 4. Khuyến Nghị Chiến Thuật Google Ads Cho Anh Dũng Iu (Nếu Triển Khai)

1. **Tận dụng khe hở Search CPC thấp (`$0.53 – $1.06`) & chỗ trống của `biblehistorychart.com`:**
   - Đối thủ Shopify 1 sản phẩm (`biblehistorychart.com`) hiện đang **bỏ ngỏ hoàn toàn Google Search & Shopping (`0 ads live`)**. Nếu anh triển khai một phiên bản biểu đồ sạch bản quyền (hoặc theo hướng `Adams Synchronological Chart 1871` / tự thiết kế dữ liệu lịch sử mới), Google Search Exact/Phrase ở các từ khoá chung như `"bible timeline chart"` (`5.400/mo`, CPC `$0.72`) và `"bible timeline chart with world history"` (`400/mo`, CPC `$1.06`) có chi phí click thấp hơn rất nhiều so với đánh trực diện vào brand `"amazing bible timeline chart"` (`$1.92`).
2. **Định vị đúng tầng giá trên Google Shopping (`$39.99 – $54.99`):**
   - Đừng đua giá rẻ với **Rose Publishing** (`$13.89–$16.99` khổ nhỏ 19.5"×26"). Tiêu đề Google Merchant Center Feed phải ghi rõ thông số vật lý vượt trội ngay đầu tiêu đề (ví dụ: **`45"x37" Giant Laminated`**, **`23-Foot Accordion Fold-Out`**, **`Includes Zoomable PDF + Magnifier`**) để khách sẵn sàng trả `$39.99–$54.99` khi nhìn lướt qua dải Shopping.
3. **Danh sách Negative Keywords bắt buộc ngày 0:**
   - Phải chặn ngay: `free`, `pdf`, `printable`, `download`, `online`, `interactive`, `etsy`, `ascension`, `jeff cavins`, `catholic` (nếu bán bản Tin Lành/Ussher), `rose book`, `pamphlet` để tránh đốt tiền vào tệp tìm file $2.80 trên Etsy hoặc pamphlet $2.99 ở Mardel.
4. **Hành động phối hợp chéo (Hand-off cho W2 & W4):**
   - **Chuyển W2 (Meta Ad Library):** Xác minh `biblehistorychart.com` / *"Really Amazing"* (2 Meta Pixel) và `LuckyBert LLC` đang có bao nhiêu mẫu Meta Ads active để chốt phần doanh thu Meta trong công thức mục 3.2.B.
   - **Chuyển W4 (Keyword Planner):** Kiểm tra GKP thật (nếu mở trên trình duyệt đã login) cho chính xác 2 cụm `"amazing bible timeline"` (không có chữ `chart`) và `"bible history chart"` tại US (`geo=2840`) để thay thế các dòng `estimated` trong `hunter_master.db`.
