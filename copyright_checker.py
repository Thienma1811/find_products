# -*- coding: utf-8 -*-
"""
Copyright & Public Domain Verification Engine (`copyright_checker.py`) — Pure Python 3.11 stdlib.

Classifies products/competitors into 3 strict legal tiers:
  - "public_domain": Verified pre-1931 original work (<1931 US public domain cutoff as of 2026)
  - "clean_self_package": Public facts/technical measurements/frameworks safe via clean-room self-packaging
  - "copyrighted_modern": Active modern copyright (1931+, modern derivative editions, trademarks, or creator brands)

Exports:
  - inspect_copyright_status(candidate: dict, fetch_live: bool = False) -> dict
"""

from __future__ import annotations

import concurrent.futures
import datetime
import html as html_lib
import json
import re
import ssl
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional, Tuple


_USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"
_MAX_LIVE_TIMEOUT_SEC = 4.5  # <= 7s total budget even with parallel storefront + Archive.org lookups

# Clean-domain & work-level verified legal registry (W1 + USCO + Public Domain research)
_VERIFIED_REGISTRY: List[Dict[str, Any]] = [
    {
        "id": "amazingbibletimeline",
        "domains": ("amazingbibletimeline.com", "biblechartsandmaps.com"),
        "keywords": ("amazing bible timeline", "bible charts and maps", "mcfate"),
        "tier": "copyrighted_modern",
        "pub_year_num": 2023,
        "badge": "Có Bản Quyền (2023)",
        "usco_query": "Amazing Bible Timeline McFate",
        "uspto_query": "Amazing Bible Timeline",
        "archive_query": "McFate world history chart bible chronology",
        "detail": (
            "KHÔNG PHẢI PUBLIC DOMAIN <1931. Bố cục vòng tròn đồng tâm gốc thuộc về Ammon M. McFate "
            "đăng ký ngày 13/06/1931 (USCO Class I, No. 4448 — tức năm 1931, không phải <1931). "
            "Phiên bản thương mại của Bible Charts and Maps, LLC / LuckyBert LLC chỉnh sửa liên tục từ 1970 "
            "đến 2024 và ghi rõ 'Copyright 2023. All Rights Reserved.' (ISBN 978-0-9761321-2-3). "
            "Cấm sao chép file đồ hoạ/PDF/thương hiệu; chỉ có dữ liệu niên biểu Ussher (1650) là sự kiện công cộng "
            "nếu tự vẽ lại layout mới 100% hoặc chuyển sang Sebastian Adams (1871 PD)."
        ),
    },
    {
        "id": "biblehistorychart",
        "domains": ("biblehistorychart.com", "bibletimelinechart.com", "thebibletimeline.myshopify.com"),
        "keywords": ("really amazing", "thebibletimeline", "1-11899647391"),
        "tier": "copyrighted_modern",
        "pub_year_num": 2026,
        "badge": "Có Bản Quyền (2026)",
        "usco_query": "1-11899647391",
        "uspto_query": "Really Amazing Bible History Chart",
        "archive_query": "bible history chart chronology",
        "detail": (
            "KHÔNG PHẢI PUBLIC DOMAIN <1931. Website thuộc vận hành của Really Amazing / The Nexan "
            "(thebibletimeline.myshopify.com), footer ghi '© 2026, Really Amazing' và Mục 24 Terms công bố "
            "hồ sơ bảo hộ U.S. Copyright Office Service Request #: 1-11899647391 (37 CFR §202.3). "
            "Sản phẩm bổ sung bộ vector minh hoạ hiện đại, biểu đồ chấm tròn Religion, mã QR 208 điểm ghim "
            "và sự kiện tới 2020–2021+. Tuyệt đối không clone file in; chỉ có niên biểu lịch sử Kinh Thánh "
            "cổ điển (Ussher 1650) là dữ liệu công cộng để tự dàn trang độc bản (clean-room)."
        ),
    },
    {
        "id": "adams_1871",
        "domains": ("adamsmapofhistory.com", "adamschart.org", "adamscentury.com"),
        "keywords": ("sebastian c. adams", "sebastian adams", "adams synchronological", "adams time chart", "adams map of history"),
        "tier": "public_domain",
        "pub_year_num": 1871,
        "badge": "PD 1871 · Sạch 100%",
        "usco_query": "Adams Synchronological Chart",
        "uspto_query": "Adams Time Chart",
        "archive_query": "Synchronological Chart Sebastian Adams 1871",
        "detail": (
            "PUBLIC DOMAIN 100% (Bản gốc 1871). Tác phẩm 'Synchronological Chart or Map of History' của "
            "Sebastian C. Adams xuất bản lần đầu tại Mỹ năm 1871 (tác giả mất năm 1898), đã hết hạn bảo hộ "
            "trước mốc 1931 từ rất lâu (17 U.S.C. § 304). Được phép phục chế scan gốc 1871 để in bán và xuất PDF. "
            "Lưu ý pháp lý: chỉ sử dụng bản gốc thế kỷ 19 từ nguồn thư viện/Archive.org; KHÔNG sao chép tên "
            "thương hiệu 'Adams Time Chart 3.0®' hay phần lời bình/bổ sung hiện đại của E275 LLC hoặc Master Books."
        ),
    },
    {
        "id": "clarence_larkin_1918",
        "domains": ("clarencelarkinbooks.com", "kjv1611.org"),
        "keywords": ("clarence larkin", "dispensational truth", "book of prophecy charts"),
        "tier": "public_domain",
        "pub_year_num": 1918,
        "badge": "PD 1918 · Sạch 100%",
        "usco_query": "Dispensational Truth Clarence Larkin",
        "uspto_query": "Clarence Larkin",
        "archive_query": "Dispensational Truth Clarence Larkin 1918",
        "detail": (
            "PUBLIC DOMAIN 100% (Xuất bản 1918). Bộ 42 biểu đồ tiên tri Kinh Thánh trong 'Dispensational Truth' "
            "của Rev. Clarence Larkin xuất bản năm 1918 tại Mỹ (tác giả mất năm 1924) — hoàn toàn nằm trước mốc "
            "1931. An toàn để phục chế vector/600DPI bán bản in hoặc PDF; tránh lấy lại phần chú thích hiện đại "
            "hay ảnh chụp sản phẩm của các NXB đương đại."
        ),
    },
    {
        "id": "histomap_1931",
        "domains": ("thehistomap.com",),
        "keywords": ("histomap", "john b. sparks"),
        "tier": "histomap_dynamic_1931",
        "pub_year_num": 1931,
        "badge": "Mở PD 01/01/2027",
        "usco_query": "The Histomap Sparks 1931",
        "uspto_query": "Histomap",
        "archive_query": "Histomap John B Sparks 1931",
        "detail": (
            "MỐC CHUYỂN TIẾP 1931 -> MỞ PUBLIC DOMAIN 01/01/2027. 'The Histomap: Four Thousand Years of World History' "
            "của John B. Sparks xuất bản năm 1931 (Rand McNally). Theo luật bản quyền Mỹ 95 năm, tác phẩm năm 1931 "
            "hết hạn bảo hộ vào hết 31/12/2026 và mở Public Domain chính thức từ ngày 01/01/2027. "
            "Khuyến nghị: chuẩn bị sẵn file phục chế & landing page trong tháng 12/2026, chỉ kích hoạt bán thương mại "
            "bản gốc 1931 từ 01/01/2027 và tránh các bản tái bản cập nhật sau 1931."
        ),
    },
    {
        "id": "kybalion_1908",
        "domains": (),
        "keywords": ("kybalion", "three initiates"),
        "tier": "public_domain",
        "pub_year_num": 1908,
        "badge": "PD 1908 · Sạch 100%",
        "usco_query": "The Kybalion 1908",
        "uspto_query": "Kybalion",
        "archive_query": "The Kybalion Three Initiates 1908",
        "detail": (
            "PUBLIC DOMAIN 100% (Xuất bản 1908). 'The Kybalion: Hermetic Philosophy' (Three Initiates, Yogi "
            "Publication Society, 1908) xuất bản tại Mỹ trước 1931 nên thuộc phạm vi công cộng hoàn toàn. "
            "Được phép đóng gói lại thành bản in, poster 7 nguyên lý Hermetic hoặc workbook PDF với thương hiệu riêng."
        ),
    },
    {
        "id": "gracian_1892",
        "domains": (),
        "keywords": ("art of worldly wisdom", "baltasar graci", "jacobs 1892"),
        "tier": "public_domain",
        "pub_year_num": 1892,
        "badge": "PD 1892 · Sạch 100%",
        "usco_query": "Art of Worldly Wisdom Baltasar Gracian",
        "uspto_query": "Black Book of Power",
        "archive_query": "Art of Worldly Wisdom Joseph Jacobs 1892",
        "detail": (
            "PUBLIC DOMAIN 100% (Bản dịch 1892). 'The Art of Worldly Wisdom' của Baltasar Gracián (bản dịch tiếng Anh "
            "của Joseph Jacobs, 1892) thuộc Public Domain 100% (<1931), có thể kết hợp với The Kybalion (1908 PD). "
            "Cảnh báo: không sao chép tên thương hiệu hay văn bản bán hàng 'The Black Book of Power®' của Stan Taylor."
        ),
    },
    {
        "id": "escoffier_1907",
        "domains": ("escoffier.edu",),
        "keywords": ("escoffier", "le guide culinaire", "mother sauces"),
        "tier": "public_domain",
        "pub_year_num": 1907,
        "badge": "PD 1907 · Sạch 100%",
        "usco_query": "Guide to Modern Cookery Escoffier",
        "uspto_query": "Escoffier",
        "archive_query": "Guide to Modern Cookery Auguste Escoffier 1907",
        "detail": (
            "PUBLIC DOMAIN 100% (Xuất bản 1907). Tác phẩm 'Le Guide Culinaire' (bản dịch tiếng Anh 'A Guide to Modern "
            "Cookery', 1907) của Auguste Escoffier xuất bản trước 1931 nên thuộc Public Domain 100%. "
            "Công thức 5 Mother Sauces và tỷ lệ nền tảng không bị độc quyền bản quyền; lưu ý tự dàn trang đồ hoạ "
            "poster mới và không dùng logo/nhãn hiệu 'Auguste Escoffier School of Culinary Arts®'."
        ),
    },
    {
        "id": "culpeper_1814",
        "domains": (),
        "keywords": ("culpeper", "complete herbal", "1814"),
        "tier": "public_domain",
        "pub_year_num": 1814,
        "badge": "PD 1814 · Sạch 100%",
        "usco_query": "Culpeper Complete Herbal",
        "uspto_query": "Culpeper Herbal",
        "archive_query": "Culpeper Complete Herbal 1814",
        "detail": (
            "PUBLIC DOMAIN 100% (Xuất bản 1814). 'Culpeper's Complete Herbal' của Nicholas Culpeper (ấn bản màu "
            "kinh điển 1814) hoàn toàn thuộc Public Domain. Có thể phục chế tranh thực vật cổ điển và văn bản gốc "
            "làm poster/sách in, lưu ý tuân thủ chính sách Google Ads không đưa tuyên bố chữa bệnh y tế (Medical Claims)."
        ),
    },
    {
        "id": "wild_plants_1919",
        "domains": (),
        "keywords": ("edible wild plants", "edible & medicinal wild plants", "foraging chart", "kho public domain thực vật"),
        "tier": "public_domain",
        "pub_year_num": 1919,
        "badge": "PD 1919 · Sạch 100%",
        "usco_query": "Edible Wild Plants 1919",
        "uspto_query": "Lost Book of Herbal Remedies",
        "archive_query": "Edible Wild Plants North America 1919",
        "detail": (
            "PUBLIC DOMAIN 100% (Ấn bản thực vật học 1919). Tranh minh hoạ thực vật ăn được & thảo dược Bắc Mỹ "
            "xuất bản năm 1919 (<1931) thuộc Public Domain 100% (cùng nhóm với Culpeper 1814 PD). "
            "Cảnh báo: chỉ dùng bản gốc <1931, tuyệt đối không sao chép nội dung sách hiện đại của Claude Davis / Nicole Apelian."
        ),
    },
    {
        "id": "grays_anatomy_1858",
        "domains": (),
        "keywords": ("gray's anatomy", "grays anatomy", "henry gray", "1858"),
        "tier": "public_domain",
        "pub_year_num": 1858,
        "badge": "PD 1858 · Sạch 100%",
        "usco_query": "Gray Anatomy 1858",
        "uspto_query": "Grays Anatomy",
        "archive_query": "Anatomy Descriptive and Surgical Henry Gray 1858",
        "detail": (
            "PUBLIC DOMAIN 100% (Xuất bản 1858). Tác phẩm giải phẫu học kinh điển 'Gray's Anatomy' (Henry Gray & "
            "Henry Vandyke Carter, 1858) thuộc Public Domain 100% (<1931). Các bản khắc gỗ giải phẫu gốc cực kỳ "
            "sắc nét để đóng gói lại thành poster treo tường, flashcards y khoa và ấn phẩm giáo dục."
        ),
    },
    {
        "id": "vintage_meridian_1912",
        "domains": ("acupunctureproducts.com",),
        "keywords": ("vintage anatomical nerve", "meridian wall chart", "y học cổ điển (<1925)"),
        "tier": "public_domain",
        "pub_year_num": 1912,
        "badge": "PD 1912 · Sạch 100%",
        "usco_query": "Anatomical Meridian Chart 1912",
        "uspto_query": "Acupuncture Products",
        "archive_query": "Gray Anatomy 1858 anatomical atlas 1912",
        "detail": (
            "PUBLIC DOMAIN 100% (Kho y học cổ điển 1912 / Gray's Anatomy 1858). Bản đồ giải phẫu hệ thần kinh & "
            "kinh lạc cổ điển trước năm 1925 thuộc Public Domain (<1931). Có thể kết hợp minh hoạ giải phẫu từ "
            "Gray's Anatomy (1858 PD) để tự dàn trang poster riêng; không sao chép layout hoặc nhãn hiệu của acupunctureproducts.com."
        ),
    },
    {
        "id": "mcguffey_1836",
        "domains": (),
        "keywords": ("mcguffey", "eclectic readers", "1836"),
        "tier": "public_domain",
        "pub_year_num": 1836,
        "badge": "PD 1836 · Sạch 100%",
        "usco_query": "McGuffey Eclectic Reader",
        "uspto_query": "McGuffey Readers",
        "archive_query": "McGuffey Eclectic First Reader 1836",
        "detail": (
            "PUBLIC DOMAIN 100% (Xuất bản 1836). Bộ sách tập đọc 'McGuffey's Eclectic Readers' của William Holmes "
            "McGuffey (1836, các ấn bản sửa đổi thế kỷ 19 tới 1879) thuộc Public Domain 100% (<1931). "
            "Được phép tái bản, đóng gói bộ Phonics Printable/Flashcards cho phụ huynh Homeschool Mỹ."
        ),
    },
    {
        "id": "modern_herbal_benchmarks",
        "domains": (
            "forgottenapothecarybook.com",
            "forgottenhomeapothecary.com",
            "apothecaryguide.com",
            "theplantbook.com",
            "thelostbookofremedies.org",
            "lostbookofherbalremedies.com",
            "barbaraoneill.com",
            "homedoctorbook.com",
            "foragersguide.com",
            "holisticguidetowellness.com",
            "thelostsuperfoods.com",
            "selfsufficientbackyard.org",
            "nogridsurvivalprojects.org",
            "lostfrontierbook.com",
        ),
        "keywords": (
            "forgotten apothecary",
            "forgotten home apothecary",
            "lost book of herbal",
            "sustain me",
            "barbara o'neill",
            "home doctor",
            "forager's guide",
        ),
        "tier": "copyrighted_modern",
        "pub_year_num": 2024,
        "badge": "Có Bản Quyền (2024)",
        "usco_query": "Forgotten Home Apothecary Global Brother",
        "uspto_query": "Forgotten Home Apothecary",
        "archive_query": "Culpeper Complete Herbal 1814",
        "detail": (
            "SẢN PHẨM GỐC CỦA ĐỐI THỦ CÓ BẢN QUYỀN HIỆN ĐẠI (Global Brother SRL / Dr. Nicole Apelian — tác giả sống, "
            "xuất bản 10/2024, USPTO Reg. No. 7,943,781 & 8,065,574, CBP COP 25-00391, USCO TXu 2-445-163). "
            "Cấm sao chép sách/PDF/ảnh/tên thương hiệu hoặc chạy bridge page. Nếu đánh ngách Thảo dược Đợt 3, chỉ làm "
            "Clean-Room PD <=1930 (Culpeper's Complete Herbal 1813/1814, King's 1898/1905, Sturtevant 1919; lưu ý Grieve "
            "1931 chỉ vào US PD từ 01/01/2027) đóng gói thành Wall Art/Field Guide không ghi tuyên bố chữa bệnh."
        ),
    },
    {
        "id": "modern_wisdom_books",
        "domains": ("bookofwisdom.com", "stantaylor.com", "masterbooks.com", "hungryminds.com"),
        "keywords": ("book of wisdom", "black book of power", "big book of history", "rebuilding civilization"),
        "tier": "copyrighted_modern",
        "pub_year_num": 2024,
        "badge": "Có Bản Quyền (2024)",
        "usco_query": "Book of Wisdom Revival",
        "uspto_query": "Book of Wisdom",
        "archive_query": "The Kybalion 1908",
        "detail": (
            "SẢN PHẨM HIỆN ĐẠI CÓ BẢN QUYỀN & NHÃN HIỆU ĐƯỢC BẢO HỘ (Harry B. Joseph / Stan Taylor / Hungry Minds / Master Books). "
            "Không được bán lại file hay dùng tên thương hiệu đối thủ. Thay thế sạch 100%: dùng The Kybalion (1908 PD), "
            "Baltasar Gracián (1892 PD), bách khoa cơ khí <1930 PD, hoặc Sebastian Adams (1871 PD)."
        ),
    },
    {
        "id": "modern_phonics_benchmarks",
        "domains": ("childrenlearningreading.com", "readingheadstart.com"),
        "keywords": ("children learning reading", "reading head start"),
        "tier": "copyrighted_modern",
        "pub_year_num": 2023,
        "badge": "Có Bản Quyền (2023)",
        "usco_query": "Children Learning Reading Jim Yang",
        "uspto_query": "Reading Head Start",
        "archive_query": "McGuffey Eclectic Reader 1836",
        "detail": (
            "CHƯƠNG TRÌNH HỌC ĐỌC ĐƯƠNG ĐẠI CÓ BẢN QUYỀN (Jim Yang / Sarah Shepard). Cấm sao chép video, giáo trình hay "
            "tên thương hiệu 'Reading Head Start®'. Hướng thay thế sạch 100%: đóng gói bộ thẻ Phonics & bài tập dựa trên "
            "McGuffey's Eclectic Readers (1836 PD) và phương pháp đánh vần chuẩn ngữ âm công cộng."
        ),
    },
    {
        "id": "clean_diy_tech_blueprints",
        "domains": ("campervanwiringdiagram.com", "mosermakes.com", "rogueengineer.com", "diydupe.com", "myshedplans.com"),
        "keywords": ("wiring diagram", "campervan", "chicken coop", "woodworking", "build plans", "shed plans"),
        "tier": "clean_self_package",
        "pub_year_num": 0,
        "badge": "Tự đóng gói · Sạch",
        "usco_query": "",
        "uspto_query": "",
        "archive_query": "Audels carpenters and builders guide 1923",
        "detail": (
            "SẠCH BẢN QUYỀN KHI TỰ ĐÓNG GÓI (17 U.S.C. § 102(b)). Thông số kích thước gỗ, cut-list, sơ đồ nguyên lý "
            "đấu nối điện 12V/Solar và kiến thức kỹ thuật cơ bản thuộc phạm vi công cộng không thể độc quyền ý tưởng. "
            "Bắt buộc tự vẽ lại sơ đồ CAD/PDF mới hoàn toàn bằng thương hiệu riêng, KHÔNG dùng tên hay copy file của "
            "TedsWoodworking® / MyShedPlans® / Moser Makes / Rogue Engineer."
        ),
    },
    {
        "id": "clean_cbt_budget_workbooks",
        "domains": ("attachmentproject.com", "shop.therapynotebooks.com", "navarrotherapy.com", "thewellnesssociety.org", "shop.thebudgetmom.com"),
        "keywords": ("cbt", "attachment", "boundaries", "budget by paycheck", "workbook", "toolkit"),
        "tier": "clean_self_package",
        "pub_year_num": 0,
        "badge": "Tự đóng gói · Sạch",
        "usco_query": "",
        "uspto_query": "",
        "archive_query": "psychology workbook self help 1920",
        "detail": (
            "SẠCH BẢN QUYỀN KHI TỰ BIÊN SOẠN (Clean-Room Self-Packaging). Khung bài tập tâm lý CBT, câu hỏi phản tư "
            "tính cách và công thức bảng tính ngân sách gia đình là phương pháp học thuật/công cụ phổ quát. "
            "Tự soạn câu chữ, thiết kế layout PDF & đặt tên thương hiệu riêng sạch 100%; tránh tuyệt đối trademark "
            "đối thủ (như 'The Budget Mom®', 'Therapy Notebooks®') và không đưa cam kết điều trị y khoa trên Google Ads."
        ),
    },
    {
        "id": "clean_science_music_charts",
        "domains": ("titan-maps.com", "musiciangoods.com", "lifesizedlearning.com"),
        "keywords": ("world of elements", "periodic table", "circle of fifths", "guitar fretboard", "life-sized", "anatomical"),
        "tier": "clean_self_package",
        "pub_year_num": 0,
        "badge": "Tự đóng gói · Sạch",
        "usco_query": "",
        "uspto_query": "",
        "archive_query": "Gray Anatomy 1858 periodic table",
        "detail": (
            "SẠCH BẢN QUYỀN KHI TỰ VẼ ĐỒ HOẠ MỚI (Dữ liệu khoa học & nhạc lý công cộng). Dữ liệu bảng tuần hoàn IUPAC, "
            "hợp âm Guitar/vòng bậc 5 (Circle of Fifths) và giải phẫu người cơ bản là tri thức khoa học công cộng không "
            "có bản quyền độc quyền (có thể đối chiếu thêm Gray's Anatomy 1858 PD). Bắt buộc tự vẽ minh hoạ & dàn trang "
            "mới 100%, không lấy lại file artwork hay trademark của Titan Maps / Musiciangoods / Life-Sized Learning."
        ),
    },
    {
        "id": "clean_pet_astrology_self_pkg",
        "domains": ("braintraining4dogs.com", "lilsouls.com", "zodicat.store"),
        "keywords": ("brain training for dogs", "birth chart", "personalized birth chart"),
        "tier": "clean_self_package",
        "pub_year_num": 0,
        "badge": "Tự đóng gói · Sạch",
        "usco_query": "",
        "uspto_query": "",
        "archive_query": "dog training obedience manual 1920",
        "detail": (
            "MÔ HÌNH TỰ ĐÓNG GÓI SẠCH BẢN QUYỀN. Kỹ thuật huấn luyện chó tích cực và thuật toán tính bản đồ sao thiên văn "
            "(ephemeris) là kiến thức/dữ liệu công cộng. Tự viết giáo trình hoặc tự code hệ thống xuất PDF bản đồ sao "
            "theo ngày sinh với template riêng; không sao chép nội dung hay thương hiệu của đối thủ."
        ),
    },
]

_MODERN_BENCHMARK_DOMAINS = {
    "jalalsamfit.com",
    "stealthhealthcookbook.com",
    "aussiefitnessbooks.com",
    "tastyshredsrecipes.com",
    "stay-fit-mom.myshopify.com",
    "lillie-eats-and-tells-shop.myshopify.com",
    "thefutur.com",
    "intelligentchange.com",
    "gregdoucette.com",
    "seancaseyfitnessstore.com",
    "cooklikeimbook.com",
    "pheasyque.com",
    "dietcheatcodes.com",
    "makaylathomas.com",
    "laurenfitfoodie.com",
    "leanwithgabi.com",
    "solin.stream",
    "michaelkory.com",
    "laurengleisberg.com",
    "theshadowworkjournal.com",
    "thegroovd.com",
    "mylifeinabook.com",
    "remento.co",
    "storyworth.com",
    "theadventurechallenge.com",
    "coffeeandbibletime.com",
    "psychologytools.com",
    "therapistaid.com",
    "readingplanets.com",
    "tedswoodworking.com",
}


def _normalize_domain(raw_domain: str) -> str:
    d = (raw_domain or "").strip().lower()
    if not d:
        return ""
    if "://" in d:
        d = urllib.parse.urlparse(d).netloc or d
    d = d.removeprefix("www.").split("/")[0].split("?")[0].strip()
    return d


def _clean_search_query(text: str, max_words: int = 6) -> str:
    txt = re.sub(r"\[[^\]]*\]|\([^)]*\)", " ", text or "")
    txt = re.sub(r"[^a-zA-Z0-9\s'-]", " ", txt)
    stop = {"the", "and", "with", "for", "of", "in", "a", "an", "wall", "chart", "poster", "bundle", "pdf", "book", "edition", "official", "store", "com"}
    words = [w for w in txt.split() if len(w) >= 3 and w.lower() not in stop]
    if not words:
        words = [w for w in re.sub(r"[^a-zA-Z0-9\s]", " ", text or "").split() if len(w) >= 2]
    return " ".join(words[:max_words]).strip()


def _build_check_urls(usco_q: str, uspto_q: str, archive_q: str) -> Dict[str, str]:
    uq = urllib.parse.quote((usco_q or "").strip() or "Bible Timeline")
    tq = urllib.parse.quote((uspto_q or "").strip() or "Bible Timeline")
    aq_clean = (archive_q or "").strip() or "chronological history chart"
    aq = urllib.parse.quote(f"({aq_clean}) AND year:[1700 TO 1930]")
    return {
        "usco": f"https://publicrecords.copyright.gov/search?query={uq}",
        "uspto": f"https://tmsearch.uspto.gov/?q={tq}",
        "archive_pd": f"https://archive.org/search?query={aq}",
    }


def _extract_year(text: str, min_y: int = 1600, max_y: int = 2035) -> Optional[int]:
    years = [int(y) for y in re.findall(r"\b(1[6-9]\d{2}|20[0-3]\d)\b", text or "") if min_y <= int(y) <= max_y]
    return years[0] if years else None


def _extract_max_modern_year(text: str) -> Optional[int]:
    years = [int(y) for y in re.findall(r"\b(19[3-9]\d|20[0-2]\d)\b", text or "")]
    return max(years) if years else None


def _scan_html_copyright_signals(html_text: str) -> List[str]:
    if not html_text:
        return []
    signals: List[str] = []
    seen = set()

    def _add(sig: str):
        clean = re.sub(r"\s+", " ", html_lib.unescape(sig)).strip(" .,-|;:")
        if clean and len(clean) >= 2 and clean.lower() not in seen:
            seen.add(clean.lower())
            signals.append(clean[:160])

    # Strip script/style blocks for cleaner text signal extraction while keeping metadata
    visible = re.sub(r"<(script|style)\b[^>]*>[\s\S]*?</\1>", " ", html_text, flags=re.IGNORECASE)
    visible = re.sub(r"<[^>]+>", " ", visible)
    visible = html_lib.unescape(visible).replace("\xa0", " ").replace("\u200b", " ")
    visible = re.sub(r"[ \t]+", " ", visible)

    for pat in (
        r"(?:©|\(c\)|&copy;)\s*(?:19|20)\d{2}(?:\s*[-–]\s*(?:19|20)?\d{2,4})?[^.\n]{0,65}",
        r"Copyright\s*(?:©|\(c\))?\s*(?:19|20)\d{2}[^.\n]{0,75}",
        r"All\s+Rights\s+Reserved[^.\n]{0,40}",
        r"ISBN(?:-1[03])?:?\s*[0-9Xx-]{10,17}",
        r"Service\s+Request\s*[#:\s]*1-[0-9]+(?:\s+under\s+37\s*CFR[^.\n]{0,35})?",
        r"(?:USPTO|U\.?S\.?A?\.?\s+Copyright\s+Office|Reg\.?\s*No\.?\s*[0-9,]{5,})",
        r"Reprinting\s+Policy\s+for\s+Commercial[^.\n]{0,60}",
    ):
        for m in re.finditer(pat, visible, flags=re.IGNORECASE):
            _add(m.group(0))
            if len(signals) >= 14:
                break

    for sym in ("®", "™"):
        for m in re.finditer(rf"([A-Za-z0-9][A-Za-z0-9'& -]{{1,36}}{re.escape(sym)})", visible):
            _add(m.group(1))
            if len(signals) >= 20:
                break

    return signals[:20]


def _fetch_url_text(url: str, timeout: float = _MAX_LIVE_TIMEOUT_SEC) -> str:
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": _USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
        return resp.read(900_000).decode("utf-8", errors="replace")


def _query_archive_org_pd(search_terms: str, timeout: float = _MAX_LIVE_TIMEOUT_SEC) -> Tuple[List[str], Optional[int]]:
    clean_q = _clean_search_query(search_terms, max_words=5)
    if not clean_q:
        return [], None

    def _run_search(query_expr: str) -> List[Dict[str, Any]]:
        params = {
            "q": f"{query_expr} AND year:[1700 TO 1930] AND mediatype:texts",
            "fl[]": ["identifier", "title", "creator", "year", "downloads"],
            "sort[]": "downloads desc",
            "rows": "3",
            "page": "1",
            "output": "json",
        }
        url = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode(params, doseq=True)
        raw = _fetch_url_text(url, timeout=timeout)
        return (json.loads(raw).get("response", {}).get("docs", []) or [])

    docs = _run_search(f"title:({clean_q})")
    if not docs:
        words = [w for w in clean_q.split() if w.lower() not in {"amazing", "ultimate", "complete", "official", "new", "modern"}]
        if len(words) >= 2:
            fallback_q = " AND ".join(words[:3])
            docs = _run_search(f"({fallback_q})")

    signals: List[str] = []
    best_year: Optional[int] = None
    for doc in docs:
        ident = doc.get("identifier", "")
        title = doc.get("title", "")
        if isinstance(title, list):
            title = title[0] if title else ""
        yr_raw = str(doc.get("year") or "")
        yr = _extract_year(yr_raw, 1700, 1930)
        if yr and best_year is None:
            best_year = yr
        dl = int(doc.get("downloads") or 0)
        signals.append(
            f"Archive.org PD <1931: {str(title)[:80]} ({yr or yr_raw or '<1931'}) "
            f"[archive.org/details/{ident}] · {dl:,} downloads"
        )
    return signals, best_year


def _collect_live_signals(domain: str, full_domain_url: str, search_name: str) -> Tuple[List[str], Optional[int]]:
    signals: List[str] = []
    archive_best_year: Optional[int] = None
    urls_to_probe: List[str] = []
    if domain and not domain.endswith("archive.org"):
        base = f"https://{domain}"
        urls_to_probe.append(base)
        urls_to_probe.append(f"{base}/pages/terms-and-conditions")
        urls_to_probe.append(f"{base}/terms-and-conditions/")
        if domain == "amazingbibletimeline.com":
            urls_to_probe.append(f"{base}/reprint-permission/")
    elif full_domain_url and "archive.org" in full_domain_url:
        u = full_domain_url if full_domain_url.startswith("http") else f"https://{full_domain_url}"
        urls_to_probe.append(u)

    def _safe_probe_page(u: str) -> List[str]:
        try:
            html = _fetch_url_text(u, timeout=_MAX_LIVE_TIMEOUT_SEC)
            return _scan_html_copyright_signals(html)
        except Exception:
            return []

    def _safe_probe_archive() -> Tuple[List[str], Optional[int]]:
        if not search_name:
            return [], None
        try:
            return _query_archive_org_pd(search_name, timeout=_MAX_LIVE_TIMEOUT_SEC)
        except Exception:
            return [], None

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
        page_futures = [pool.submit(_safe_probe_page, u) for u in urls_to_probe[:4]]
        arch_future = pool.submit(_safe_probe_archive)
        seen = set()
        for pf in page_futures:
            try:
                for s in pf.result(timeout=6.5):
                    if s.lower() not in seen:
                        seen.add(s.lower())
                        signals.append(s)
            except Exception:
                pass
        try:
            arch_sigs, archive_best_year = arch_future.result(timeout=6.5)
            for s in arch_sigs:
                if s.lower() not in seen:
                    seen.add(s.lower())
                    signals.append(s)
        except Exception:
            pass

    return signals, archive_best_year


def _resolve_histomap_tier(today: Optional[datetime.date] = None) -> Tuple[str, str]:
    ref_day = today or datetime.date.today()
    if ref_day >= datetime.date(2027, 1, 1):
        return "public_domain", "PD 1931 · Sạch 100%"
    return "copyrighted_modern", "Mở PD 01/01/2027"


def inspect_copyright_status(candidate: dict, fetch_live: bool = False) -> dict:
    """
    Inspect copyright & Public Domain status (<1931 rule in US Copyright Law) for a candidate dict.

    Args:
        candidate: Dict with optional keys such as title, author, pub_year, competitor_domain,
                   slug, copyright_status, niche, fb_brand_query, source_origin.
        fetch_live: When True, executes HTTP probes (timeout <= 7s total) on storefront HTML/Terms
                    and Internet Archive <1931 search to gather live copyright/TM signals.

    Returns:
        Dict containing:
          - copyright_tier: 'public_domain' | 'clean_self_package' | 'copyrighted_modern'
          - pub_year_num: int (e.g. 1871, 1918, 1931, 2023, 2026, or 0 for undated public facts)
          - copyright_badge_label: concise UI table badge string
          - copyright_detail: clear legal explanation with USCO/PD basis
          - live_signals: list[str]
          - check_urls: dict with keys 'usco', 'uspto', 'archive_pd'
    """
    cand = dict(candidate or {})
    raw_dom = str(cand.get("competitor_domain") or cand.get("domain") or "").strip()
    dom = _normalize_domain(raw_dom)
    title = str(cand.get("title") or "").strip()
    author = str(cand.get("author") or "").strip()
    pub_year_str = str(cand.get("pub_year") or "").strip()
    slug = str(cand.get("slug") or "").strip().lower()
    cstatus = str(cand.get("copyright_status") or "").strip()
    niche = str(cand.get("niche") or "").strip()
    brand_q = str(cand.get("fb_brand_query") or "").strip()

    # Primary text excluding comparative/parenthetical references when matching exact works
    primary_bag = f"{slug} {title} {author} {pub_year_str}".lower()
    full_bag = f"{primary_bag} {cstatus} {niche} {dom}".lower()

    matched_entry: Optional[Dict[str, Any]] = None

    # 1. Special priority disambiguation: PD 1919 botanical chart vs modern herbal book benchmarks
    if dom == "lostbookofherbalremedies.com" and ("1919" in primary_bag or "edible" in slug or "wild plants" in title.lower()):
        matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "wild_plants_1919")
    # 2. Special priority disambiguation: Gracián 1892 / Kybalion 1908 vs Stan Taylor's modern brand
    elif dom == "stantaylor.com" and ("worldly wisdom" in primary_bag or "graci" in primary_bag or "1892" in primary_bag):
        matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "gracian_1892")
    # 3. Special priority disambiguation: Gray's Anatomy 1858 vs 1912 meridian plates
    elif any(k in primary_bag for k in ("gray's anatomy", "grays anatomy", "henry gray", "1858")):
        matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "grays_anatomy_1858")
    # 4. Special priority: explicit keyword match for iconic PD works (Culpeper 1814, Kybalion 1908, McGuffey 1836, Escoffier 1907, etc.)
    elif any(k in primary_bag for k in ("culpeper", "complete herbal", "1814")):
        _herbal_modern_markers = (
            "forgottenhomeapothecary",
            "forgottenapothecarybook",
            "apothecaryguide",
            "theplantbook",
            "thelostbookofremedies",
            "foragersguide",
            "holisticguidetowellness",
        )
        if dom not in _MODERN_BENCHMARK_DOMAINS and not any(m in dom for m in _herbal_modern_markers):
            matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "culpeper_1814")
    elif any(k in primary_bag for k in ("kybalion", "three initiates")):
        if dom != "bookofwisdom.com":
            matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "kybalion_1908")
    elif "mcguffey" in primary_bag and dom not in ("childrenlearningreading.com", "readingheadstart.com"):
        matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "mcguffey_1836")

    # 5. Match by exact domain in verified registry
    if matched_entry is None and dom:
        for entry in _VERIFIED_REGISTRY:
            if dom in entry["domains"]:
                matched_entry = entry
                break

    # 6. Match by strong work keywords when no domain matched
    if matched_entry is None:
        for entry in _VERIFIED_REGISTRY:
            if any(kw in primary_bag for kw in entry["keywords"]):
                matched_entry = entry
                break

    # 7. Special case: id=18 TedsWoodworking blueprints explicitly marked PD <1930 vs id=78 X-Ray capture
    if matched_entry is None and dom == "tedswoodworking.com" and ("<1930" in cstatus or "public domain" in cstatus.lower()):
        matched_entry = next(e for e in _VERIFIED_REGISTRY if e["id"] == "clean_diy_tech_blueprints")

    search_hint = brand_q or _clean_search_query(title or author or dom)
    live_signals: List[str] = []
    arch_year: Optional[int] = None
    if fetch_live:
        live_signals, arch_year = _collect_live_signals(dom, raw_dom, search_hint)

    if matched_entry is not None:
        tier = matched_entry["tier"]
        badge = matched_entry["badge"]
        pub_num = int(matched_entry["pub_year_num"])
        if tier == "histomap_dynamic_1931":
            tier, badge = _resolve_histomap_tier()
        urls = _build_check_urls(
            matched_entry["usco_query"] or search_hint,
            matched_entry["uspto_query"] or brand_q or dom,
            matched_entry["archive_query"] or search_hint,
        )
        return {
            "copyright_tier": tier,
            "pub_year_num": pub_num,
            "copyright_badge_label": badge,
            "copyright_detail": matched_entry["detail"],
            "live_signals": live_signals,
            "check_urls": urls,
        }

    # --- Generic / Archive.org / Unlisted Candidate Classification ---
    ia_year = _extract_year(f"{pub_year_str} {title}", 1600, 1930)
    is_ia_pd = (
        "archive.org" in raw_dom.lower()
        or cand.get("source_origin") == "ia_harvest"
        or ("public domain" in f"{pub_year_str} {cstatus}".lower() and ia_year is not None)
    )
    if is_ia_pd:
        yr = ia_year or arch_year or 1920
        return {
            "copyright_tier": "public_domain",
            "pub_year_num": yr,
            "copyright_badge_label": f"PD {yr} · Sạch 100%",
            "copyright_detail": (
                f"Tác phẩm gốc xuất bản năm {yr} (<1931) — thuộc Public Domain theo luật bản quyền Mỹ. "
                "Được phép phục chế scan/vector bán trực tiếp hoặc đóng gói PDF/Poster thương hiệu riêng; "
                "chỉ cần tránh dùng lại phần lời bình hoặc thiết kế bìa mới của các nhà xuất bản hiện đại."
            ),
            "live_signals": live_signals,
            "check_urls": _build_check_urls(search_hint, brand_q or search_hint, search_hint),
        }

    is_clean_self_pkg = any(
        cue in full_bag
        for cue in (
            "tự biên soạn",
            "tự đóng gói",
            "tự thiết kế",
            "tự tạo hệ thống",
            "tự dựng web",
            "sạch bản quyền",
            "sạch 100%",
            "không bị độc quyền",
            "bản vẽ kích thước kỹ thuật",
        )
    ) and dom not in _MODERN_BENCHMARK_DOMAINS

    if is_clean_self_pkg:
        return {
            "copyright_tier": "clean_self_package",
            "pub_year_num": 0,
            "copyright_badge_label": "Tự đóng gói · Sạch",
            "copyright_detail": (
                "Sản phẩm thuộc nhóm tri thức công cộng / thông số kỹ thuật / khung bài tập phổ quát (không gắn "
                "bản quyền độc quyền cho ý tưởng theo 17 U.S.C. § 102(b)). An toàn pháp lý khi tự thiết kế đồ hoạ, "
                "soạn câu chữ và bán dưới thương hiệu riêng; không dùng tên brand hay copy file của đối thủ."
            ),
            "live_signals": live_signals,
            "check_urls": _build_check_urls(search_hint, brand_q or dom, search_hint),
        }

    # Live signal inference for unknown domains/queries
    live_modern_year = _extract_max_modern_year(" ".join(s for s in live_signals if not s.startswith("Archive.org PD")))
    has_live_modern_notice = any(
        any(tok in s.lower() for tok in ("©", "copyright", "all rights reserved", "service request", "isbn", "®", "™"))
        for s in live_signals
        if not s.startswith("Archive.org PD")
    )

    if not dom and arch_year and not has_live_modern_notice:
        return {
            "copyright_tier": "public_domain",
            "pub_year_num": arch_year,
            "copyright_badge_label": f"PD {arch_year} · Sạch 100%",
            "copyright_detail": (
                f"Tìm thấy bản gốc năm {arch_year} (<1931) khớp trên Internet Archive. Thuộc phạm vi Public Domain "
                "nếu sử dụng đúng ấn bản gốc trước 1931 và không lấy phần biên tập/bìa hiện đại."
            ),
            "live_signals": live_signals,
            "check_urls": _build_check_urls(search_hint, search_hint, search_hint),
        }

    modern_year = live_modern_year or _extract_max_modern_year(f"{pub_year_str} {cstatus}") or 0
    if modern_year == 1931 and ("1931" in pub_year_str or "01/01/2027" in full_bag):
        tier_31, badge_31 = _resolve_histomap_tier()
        return {
            "copyright_tier": tier_31,
            "pub_year_num": 1931,
            "copyright_badge_label": badge_31,
            "copyright_detail": (
                "Ấn phẩm mốc năm 1931 — theo luật bản quyền Mỹ 95 năm, tác phẩm xuất bản năm 1931 hết hạn bảo hộ "
                "vào hết 31/12/2026 và mở Public Domain từ ngày 01/01/2027 (nếu có gia hạn năm 1958–1959)."
            ),
            "live_signals": live_signals,
            "check_urls": _build_check_urls(search_hint, brand_q or dom, search_hint),
        }

    badge_modern = f"Có Bản Quyền ({modern_year})" if modern_year >= 1932 else "Có Bản Quyền (Modern)"
    return {
        "copyright_tier": "copyrighted_modern",
        "pub_year_num": modern_year if modern_year >= 1932 else 0,
        "copyright_badge_label": badge_modern,
        "copyright_detail": (
            f"Thương hiệu / ấn phẩm đương đại ({dom or title or 'Modern Brand'}) mặc định được bảo hộ bản quyền "
            "& nhãn hiệu (Copyright / Trademark). Chỉ nên học cấu trúc phễu, giá bán & từ khoá; nếu triển khai "
            "phải chuyển sang ấn bản Public Domain <1931 tương đương hoặc tự biên soạn hoàn toàn độc bản (clean-room)."
        ),
        "live_signals": live_signals,
        "check_urls": _build_check_urls(brand_q or search_hint, brand_q or dom or search_hint, search_hint),
    }


__all__ = ["inspect_copyright_status"]
