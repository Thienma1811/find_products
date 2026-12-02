# -*- coding: utf-8 -*-
"""
Embedded AI Brain (`ai_brain.py`) — Pure Python 3.11 stdlib REST client supporting:
- Gemini 2.5 Pro / Flash (with Google Search Grounding for live product discovery)
- Claude Opus 5.5 / Sonnet 4.6
- OpenAI GPT-4.1
Provides 8-Layer Deep Strategic Product Analysis and Adams-Map-Benchmark Product Discovery.
"""

import json
import re
import urllib.request

from adams_hunter import compute_adams_similarity


REQUIRED_ANALYSIS_KEYS = (
    "product_teardown",
    "adams_fit_verdict",
    "strengths",
    "weaknesses_and_attack",
    "ad_platforms",
    "target_audience",
    "copyright_and_risk",
    "offer_and_upsell_plan",
)


def parse_strict_analysis_json(raw_text: str) -> dict:
    """Strip markdown fences, parse JSON object, and ensure all 8 required analysis sections exist."""
    txt = (raw_text or "").strip()
    txt = re.sub(r"^```(?:json)?\s*", "", txt, flags=re.I)
    txt = re.sub(r"\s*```$", "", txt)
    start = txt.find("{")
    end = txt.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("AI response did not contain a valid JSON object.")
    obj = json.loads(txt[start : end + 1])
    for k in REQUIRED_ANALYSIS_KEYS:
        if k not in obj:
            raise ValueError(f"Missing required analysis key: {k}")
    return obj


def build_baseline_analysis(candidate: dict) -> dict:
    """
    Build a rich, specific 8-layer strategic teardown for any candidate immediately (0 API latency, 100% coverage),
    distinguishing physical-dominant products from pure digital PDFs and scoring against the Adams Map benchmark.
    """
    title = candidate.get("title") or "Sản phẩm"
    dom = (candidate.get("competitor_domain") or "").replace("https://", "").replace("www.", "").split("/")[0]
    niche = candidate.get("niche") or "Ấn phẩm chuyên đề"
    pform = candidate.get("product_form") or "hybrid_physical_dominant"
    phys_note = candidate.get("physical_strength_note") or ""
    price = float(candidate.get("sale_price") or 39.99)
    max_b = float(candidate.get("max_bundle_price") or max(price * 1.6, 59.99))
    cost = float(candidate.get("unit_cost_est") or 0.0)
    sku_count = int(candidate.get("sku_count") or 1)
    vol = int(candidate.get("total_volume") or 0)
    cpc = float(candidate.get("avg_cpc") or 1.50)
    gads_ar = candidate.get("gads_ar_id") or ""
    gads_adv = candidate.get("gads_advertiser") or ""
    gads_status = candidate.get("google_search_ads") or ""
    cstatus = candidate.get("copyright_status") or ""

    adams_score, adams_reasons = compute_adams_similarity(candidate)

    # 1. Product Teardown (Physical vs PDF clarity)
    if pform == "physical_chart":
        teardown = (
            f"【BIỂU ĐỒ / BẢN IN KHỔ LỚN VẬT LÝ CHỦ LỰC】 {title} ({dom}) thuộc đúng nhóm sản phẩm vật lý in khổ lớn gập accordion hoặc cán màng đóng ống "
            f"giống hệt cấu trúc vật lý của adamsmapofhistory.com. Giá bán lẻ ${price:.2f} (bundle ${max_b:.2f}), giá vốn in + đóng gói nhẹ ~${cost:.1f}/bản. "
            f"{phys_note}"
        )
    elif pform == "hybrid_physical_dominant":
        note_suffix = f" {phys_note}" if phys_note else ""
        teardown = (
            f"【VẬT LÝ BÁN MẠNH HƠN + TẶNG/KÈM PDF】 Dù trên trang {dom} có nhắc tới bản Digital PDF, sản phẩm chủ lực gánh 80–90% doanh thu thực tế là "
            f"BẢN IN VẬT LÝ giao tận nhà tại Mỹ (${price:.2f} + phí ship, gộp bundle lên ${max_b:.2f}, COGS ~${cost:.1f}). "
            f"Bản PDF chỉ đóng vai trò mồi chốt đơn (Instant Access) hoặc Order Bump tăng biên lãi.{note_suffix}"
        )
    elif pform == "physical_book_kit":
        teardown = (
            f"【SÁCH BÌA CỨNG / BỘ KIT VẬT LÝ 100%】 {title} ({dom}) là sản phẩm vật lý hoàn toàn (COGS ~${cost:.1f}, bán ${price:.2f} – ${max_b:.2f}), "
            f"khách hàng Mỹ mua vì trải nghiệm cầm nắm thực tế hoặc làm quà tặng gia đình. {phys_note}"
        )
    else:
        teardown = (
            f"【100% SẢN PHẨM SỐ PDF / BLUEPRINT ($0 COGS)】 {title} ({dom}) bán hoàn toàn dưới dạng tài liệu số tải ngay sau thanh toán "
            f"(${price:.2f}, gói mở rộng ${max_b:.2f}). Không tốn chi phí in ấn hay kho vận (COGS = $0, biên lãi gộp ~93.5% sau phí cổng Stripe/PayPal). {phys_note}"
        )

    # 2. Adams Fit Verdict
    verdict = (
        f"Điểm khớp chuẩn Adams Map: {adams_score}/100 ({'Rất sát chuẩn — Ưu tiên triển khai ngay' if adams_score >= 85 else 'Khá phù hợp — Khai thác theo ngách'}). "
        + " · ".join(adams_reasons[:4])
    )

    # 3. Strengths
    strengths = [
        f"Tập trung phễu {'đúng 1 sản phẩm duy nhất (1 SP)' if sku_count == 1 else f'tinh gọn ({sku_count} SKU)'}, khách từ Google Search vào hiểu ngay giá trị trong 3 giây mà không bị lạc trong danh mục tạp hoá.",
        f"Biên lợi nhuận gộp cực dày: bán ${price:.2f} (bundle ${max_b:.2f}) với COGS {'$0 (100% file số)' if cost == 0 else f'~${cost:.1f} (~{int(cost / max(price, 1) * 100)}% giá lẻ)'}, chịu được CPA Google Search lên tới ${max(18.0, price - cost - 12):.0f}/đơn.",
        f"Cầu tìm kiếm tại Mỹ đạt ~{vol:,} lượt/tháng với CPC trung bình ${cpc:.2f} — người tìm gõ đúng tên ấn phẩm/giải pháp nên tỷ lệ chuyển đổi (CVR) cao vượt trội so với từ khoá chung.",
    ]
    if gads_ar:
        strengths.append(f"Đã xác minh nhà quảng cáo {gads_adv or gads_ar} đang chạy Google Ads Live ({gads_status}) — bằng chứng sống cho thấy phễu đang đẻ lãi thực tế.")

    # 4. Weaknesses & Attack Angle
    weaknesses = [
        f"Điểm yếu giao diện & tốc độ của {dom}: thiết kế kiểu landing page chữ dài cổ điển hoặc thiếu bộ xem trước trực quan (Interactive Zoom / Flipbook) -> Dựng bản web Studio mới có mục 'Xem thử từng trang / Phóng to chi tiết' để tăng CVR thêm 25–40%.",
        (
            f"Đối thủ đang bỏ ngỏ hoặc chạy rất mỏng trên Google Search & Google Shopping ({gads_status}) trong khi dồn tiền vào Social/Affiliate -> Chạy Exact + Phrase Match bộ từ khoá tên riêng và ngách sát sườn để hứng trọn khách đã xem quảng cáo nơi khác."
            if not gads_ar
            else f"Đối thủ {gads_adv or dom} đang chạy {gads_status} nhưng mẫu quảng cáo Search còn đơn điệu -> Đánh bằng Sitelinks 'Bản In Khổ Lớn + Tặng Ngay PDF', Callout 'Ship Nhanh Từ Kho Mỹ / Tải Ngay 30 Giây' và gói Combo 2 bản giá hời hơn."
        ),
        "Chưa khai thác tối đa giỏ hàng 3 tầng -> Cài sẵn 3 mức chọn (1 Bản lẻ / Combo 2 Bản Gia đình - Tiết kiệm 25% / Gói Trọn Bộ Vật lý + PDF) kèm 2 ô tick Order Bump $9.99–$14.99 ngay trên nút Thanh toán.",
    ]

    # 5. Ad Platforms Matrix
    ad_platforms = {
        "google_search": (
            f"ĐANG CHẠY LIVE ({gads_status} · Mã {gads_ar}) — Tập trung bắt nhóm từ khoá thương hiệu và tên tác phẩm."
            if gads_ar
            else f"CƠ HỘI HỞ SƯỜN ({gads_status}) — Lượng tìm kiếm ~{vol:,}/tháng ở CPC ~${cpc:.2f} nhưng chưa bị độc chiếm trên Google Search."
        ),
        "google_shopping": f"Dải giá hiển thị: {candidate.get('shopping_price') or f'${price:.2f} – ${max_b:.2f}'} ({candidate.get('google_shopping_ads') or 'Ít đối thủ chạy Shopping chuẩn SEO ảnh'}).",
        "meta_fb_ig": f"Kênh mồi cầu chính ({candidate.get('fb_ads_status') or 'Video mở hộp / lật trang sách & biểu đồ thu hút bình luận gia đình Mỹ'}).",
        "tiktok_reels": (
            "Rất mạnh với định dạng video 15–30s quay cận cảnh trải tờ biểu đồ / lật trang sách in màu trên bàn gỗ."
            if pform != "digital_only_pdf"
            else "Kênh kéo traffic tự nhiên từ các clip hướng dẫn ngắn (Reels/TikTok/Shorts) dẫn link về bio và tạo lượng search tên brand trên Google."
        ),
        "youtube_vsl_affiliate": (
            "Chạy mạnh phễu Video Sales Letter (VSL) dài + mạng lưới Affiliate (ClickBank/Digistore24) đẩy hàng chục nghìn lượt tìm tên sách lên Google mỗi tuần."
            if pform == "hybrid_physical_dominant"
            else "YouTube review / hướng dẫn chuyên môn đóng vai trò nguồn uy tín đẩy khách gõ tên sản phẩm trên Google."
        ),
    }

    # 6. Target Audience Persona
    if "lịch sử" in niche.lower() or "kinh thánh" in niche.lower():
        audience = {
            "demographics": "Phụ huynh Homeschool Mỹ, gia đình Cơ Đốc giáo, mục sư, giáo viên lịch sử và người lớn tuổi yêu thích lịch sử (32–68 tuổi, thu nhập hộ gia đình $65k+, tập trung mạnh tại Texas, Florida, Ohio, Tennessee, California).",
            "buying_triggers": "Muốn con cái rời màn hình điện thoại để học lịch sử thế giới & Kinh Thánh qua một tờ biểu đồ trực quan treo tường hoặc trải trên bàn ăn; mua làm quà tặng ý nghĩa cho ông bà/nhà thờ.",
            "search_intent_profile": "Xem thấy video/bài đăng trên Facebook rồi mở Google gõ thẳng tên biểu đồ ('adams map of history', 'amazing bible timeline', 'bible history wall chart') để tìm nơi mua uy tín.",
        }
    elif any(k in niche.lower() for k in ("thảo dược", "sinh tồn", "herbal", "apothecary", "survival")):
        brand_kw = (candidate.get("fb_brand_query") or title[:40]).lower()
        audience = {
            "demographics": "Người Mỹ trung niên & cao tuổi (42–72 tuổi) sống ở vùng ngoại ô/nông thôn, yêu thích tự cung tự cấp (Homesteading), thảo dược tự nhiên và chuẩn bị dự phòng cho gia đình.",
            "buying_triggers": "Không muốn phụ thuộc hoàn toàn vào thuốc tây đắt đỏ; muốn có một cuốn sách/biểu đồ in giấy cầm tay tra cứu ngay cả khi mất điện hoặc mất internet.",
            "search_intent_profile": f"Xem video VSL/Reels/Native Ads rồi mở Google tìm thẳng tên sách hoặc ngách ('{brand_kw}', 'apothecary book', 'herbal remedies book') để kiểm tra giá hoặc mua nhanh không phải nghe hết VSL.",
        }
    elif "nấu ăn" in niche.lower() or "thể hình" in niche.lower():
        audience = {
            "demographics": "Nam & nữ Mỹ 22–44 tuổi tập gym, bận rộn, muốn giảm mỡ giữ cơ bằng các món ăn ngon dễ nấu bằng Slow Cooker / Air Fryer.",
            "buying_triggers": "Ngán ức gà luộc khô khan; thấy clip đầu bếp nấu món Burrito/Pasta giàu protein hấp dẫn nên muốn mua trọn bộ công thức tính sẵn Macro.",
            "search_intent_profile": "Gõ thẳng tên đầu bếp hoặc tên bộ sách ('stealth health cookbook', 'jalalsamfit recipes', 'aussie fitness ebook') trên Google Search.",
        }
    elif "trẻ nhỏ" in niche.lower() or "thú cưng" in niche.lower():
        audience = {
            "demographics": "Các bà mẹ trẻ Mỹ (26–44 tuổi) có con từ 2–8 tuổi hoặc chủ nuôi chó cưng tại nhà ở Mỹ.",
            "buying_triggers": "Lo con chậm đọc/viết chữ xấu hoặc đau đầu vì chó cưng sủa/cắn phá; sẵn sàng chi $45–$75 ngay nếu thấy phương pháp trực quan tại nhà.",
            "search_intent_profile": "Tìm tên bộ học liệu đã thấy trên quảng cáo ('the groovd handwriting', 'children learning reading', 'brain training for dogs').",
        }
    else:
        audience = {
            "demographics": f"Khách hàng Mỹ 28–62 tuổi quan tâm sâu tới ngách {niche}, có thói quen mua sắm trực tiếp trên các web chuyên biệt (DTC Single-Product Store).",
            "buying_triggers": "Cần một tài liệu/biểu đồ/bản vẽ đóng gói trọn gói giải quyết gọn vấn đề hoặc làm quà tặng độc đáo mà Amazon không có bản đóng gói tương đương.",
            "search_intent_profile": f"Gõ trực tiếp tên sản phẩm hoặc thương hiệu ({candidate.get('fb_brand_query') or title[:35]}) trên Google sau khi bắt gặp trên mạng xã hội.",
        }

    # 7. Copyright & Risk Playbook
    ctier = (candidate.get("copyright_tier") or "").strip().lower()
    if ctier == "public_domain" or (not ctier and ("public domain" in cstatus.lower() or "1871" in cstatus.lower() or "1918" in cstatus.lower())):
        risk = (
            f"【AN TOÀN BẢN QUYỀN 100% — PUBLIC DOMAIN】 ({cstatus}). Tác phẩm gốc đã hết hạn bản quyền tại Mỹ. "
            "Anh iu được phép phục chế file in chất lượng cao, chạy thẳng tên tác phẩm lịch sử trên Google Search & Shopping, kết hợp đặt tên Store/Thương hiệu xuất bản riêng để bảo vệ tài khoản lâu dài."
        )
    elif ctier == "copyrighted_modern":
        risk = (
            f"【CASE MẪU THAM CHIẾU PHỄU — KHÔNG CHẠY TRỰC TIẾP】 ({cstatus}). Sản phẩm gốc thuộc quyền sở hữu thương hiệu/tác giả hiện đại. "
            "Không sao chép sách/PDF, không chạy Google Shopping gắn bonus số hay landing page chứa cam kết chữa bệnh; nếu đánh ngách này chỉ mượn cấu trúc phễu để đóng gói bản Clean-Room / Public Domain (<=1930) dưới thương hiệu riêng."
        )
    elif ctier == "clean_self_package" or (not ctier and (pform == "physical_chart" or "bản vẽ" in niche.lower())):
        risk = (
            f"【THUẬN LỢI TỰ ĐÓNG GÓI THƯƠNG HIỆU RIÊNG】 ({cstatus}). Các dữ kiện lịch sử, Kinh Thánh, nhạc lý, bảng tuần hoàn hay kích thước kỹ thuật DIY là kiến thức chung không bị độc quyền. "
            "Cách làm chuẩn: tự dàn trang đồ hoạ/layout mới dưới tên Brand của anh iu, tuyệt đối không copy nguyên văn ảnh chụp hay logo đã đăng ký của đối thủ."
        )
    else:
        risk = (
            f"【CASE MẪU THAM CHIẾU PHỄU — CẦN ĐÓNG GÓI BIẾN THỂ SẠCH】 ({cstatus}). Đây là sản phẩm của tác giả/thương hiệu đương đại đang sống. "
            "Không bê nguyên file sách hay mạo danh tên tác giả để tránh DMCA/khoá tài khoản Google Ads; hãy dùng cấu trúc phễu 1 sản phẩm + mức giá + upsell này để đóng gói ấn phẩm tự biên soạn hoặc ấn phẩm Public Domain cùng ngách."
        )

    # 8. Offer & Upsell Plan
    offer_plan = (
        f"• Gói 1 (Mồi so sánh): 1 Bản chuẩn giá ${price:.2f} (+ ${'0.00 giao qua Email ngay' if cost == 0 else '6.95 ship Mỹ'}).\n"
        f"• Gói 2 (Bán chạy nhất — Mặc định chọn sẵn): Combo 2 Bản Gia đình / Tặng bạn bè + Tặng kèm File PDF & Audio giá ${min(max_b, round(price * 1.65, 2)):.2f} (Miễn phí ship).\n"
        f"• Gói 3 (Đẩy AOV đỉnh): Collector / Classroom Pack đầy đủ phụ kiện & toàn bộ tài liệu mở rộng giá ${max_b:.2f}.\n"
        f"• Order Bump ngay giỏ hàng: Tick chọn thêm 'Bản PDF Phóng To Độ Phân Giải Cao + Sổ Tay Tra Cứu Nhanh' chỉ +$12.99 ($0 cost) -> Đẩy AOV thực tế vượt ${max(50.0, float(candidate.get('target_aov') or 52.0)):.0f}."
    )

    return {
        "product_teardown": teardown,
        "adams_fit_verdict": verdict,
        "strengths": strengths,
        "weaknesses_and_attack": weaknesses,
        "ad_platforms": ad_platforms,
        "target_audience": audience,
        "copyright_and_risk": risk,
        "offer_and_upsell_plan": offer_plan,
    }


def call_llm_json(
    provider: str,
    api_key: str,
    system_prompt: str,
    user_prompt: str,
    enable_web_search: bool = False,
) -> dict:
    """Call Gemini API (with optional Google Search Grounding), Claude API, or OpenAI API using pure Python stdlib."""
    prov = (provider or "gemini").lower().strip()
    key = (api_key or "").strip()
    if not key:
        raise ValueError(f"Chưa cấu hình API Key cho {prov.upper()} trong mục Cấu hình API.")

    if prov == "gemini":
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent?key={key}"
        payload = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
            "generationConfig": {"temperature": 0.25},
        }
        if enable_web_search:
            payload["tools"] = [{"google_search": {}}]
        else:
            payload["generationConfig"]["responseMimeType"] = "application/json"

        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        parts = data.get("candidates", [{}])[0].get("content", {}).get("parts", [])
        text = "\n".join(p.get("text", "") for p in parts if p.get("text"))
        return parse_strict_analysis_json(text) if "product_teardown" in text else json.loads(
            re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.I)
        )

    if prov == "claude":
        url = "https://api.anthropic.com/v1/messages"
        payload = {
            "model": "claude-opus-5-5",
            "max_tokens": 4096,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_prompt}],
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-api-key": key,
                "anthropic-version": "2023-06-01",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = json.loads(resp.read().decode("utf-8", errors="replace"))
        text = "\n".join(b.get("text", "") for b in data.get("content", []) if b.get("type") == "text")
        return parse_strict_analysis_json(text) if "product_teardown" in text else json.loads(
            re.sub(r"^```(?:json)?\s*|\s*```$", "", text.strip(), flags=re.I)
        )

    # OpenAI fallback
    url = "https://api.openai.com/v1/chat/completions"
    payload = {
        "model": "gpt-4.1",
        "temperature": 0.25,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {key}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    text = data["choices"][0]["message"]["content"]
    return parse_strict_analysis_json(text) if "product_teardown" in text else json.loads(text)


def analyze_product_deep(candidate: dict, live_html_excerpt: str, provider: str, api_key: str) -> dict:
    """Run deep 8-layer strategic analysis on a candidate using the selected AI provider (or enhanced baseline if no key)."""
    if not (api_key or "").strip():
        return build_baseline_analysis(candidate)

    sys_prompt = (
        "Bạn là chuyên gia phân tích sản phẩm Dropship & Google Search Ads thị trường Mỹ theo chuẩn mực case study "
        "adamsmapofhistory.com (AOV $50, COGS <=35% hoặc PDF $0, ROAS 7.0x, bắt sóng tìm kiếm tên riêng từ Social/Display). "
        "Trả về DUY NHẤT 1 JSON object hợp lệ bằng tiếng Việt có đúng 8 trường: "
        "product_teardown (nêu cực rõ sản phẩm vật lý hay PDF bán mạnh hơn, quy cách, giá vốn), "
        "adams_fit_verdict (đối chiếu 6 trục với Adams Map), "
        "strengths (mảng 3-4 ý sắc bén), "
        "weaknesses_and_attack (mảng 3-4 điểm yếu của đối thủ kèm góc đánh thắng), "
        "ad_platforms (object gồm google_search, google_shopping, meta_fb_ig, tiktok_reels, youtube_vsl_affiliate), "
        "target_audience (object gồm demographics, buying_triggers, search_intent_profile), "
        "copyright_and_risk (phân loại Public Domain vs Tự đóng gói vs Tham chiếu phễu), "
        "offer_and_upsell_plan (cấu trúc 3 tầng giá + Order Bump đẩy AOV >= $50)."
    )
    user_prompt = json.dumps(
        {
            "candidate": {
                k: candidate.get(k)
                for k in (
                    "title",
                    "competitor_domain",
                    "niche",
                    "product_form",
                    "format_label",
                    "physical_strength_note",
                    "sale_price",
                    "max_bundle_price",
                    "unit_cost_est",
                    "sku_count",
                    "copyright_status",
                    "google_search_ads",
                    "gads_ar_id",
                    "total_volume",
                    "avg_cpc",
                )
            },
            "live_html_headings_and_excerpt": (live_html_excerpt or "")[:4500],
        },
        ensure_ascii=False,
    )
    res = call_llm_json(provider, api_key, sys_prompt, user_prompt, enable_web_search=(provider == "gemini"))
    return parse_strict_analysis_json(json.dumps(res, ensure_ascii=False))


def discover_adams_like_products(
    focus_prompt: str,
    existing_domains: list[str],
    provider: str,
    api_key: str,
    count: int = 6,
) -> list[dict]:
    """Use the AI Brain (with Gemini Google Search Grounding when available) to discover new Adams-Map-like 1-product stores."""
    sys_prompt = (
        "Bạn là bộ não săn sản phẩm Dropship & Ấn phẩm In/Số chạy Google Search Ads sang Mỹ theo chuẩn adamsmapofhistory.com "
        "(1 sản phẩm chủ lực có tên thương hiệu/tác phẩm riêng: biểu đồ lịch sử/kinh thánh/khoa học/nhạc lý/giải phẫu khổ lớn, "
        "sách thảo dược/sinh tồn/học liệu trẻ em 1 sản phẩm, hoặc bản vẽ DIY/cookbook PDF giá cao >= $35). "
        "TUYỆT ĐỐI KHÔNG lấy sàn TMĐT (Amazon, Etsy, Walmart, eBay) và không trùng danh sách domain đã có. "
        "Trả về JSON object dạng: {\"candidates\": [{\"domain\": \"example.com\", \"brand\": \"Tên Brand\", \"title\": \"Tên sản phẩm\", \"niche\": \"Tên ngách\", \"keywords\": [\"kw 1\", \"kw 2\"]}]}"
    )
    user_prompt = (
        f"Tìm {count} website 1 sản phẩm có thương hiệu riêng tại Mỹ khớp yêu cầu: {focus_prompt or 'Biểu đồ khổ lớn, ấn phẩm lịch sử/kinh thánh/thảo dược/học liệu/DIY giống adamsmapofhistory.com, giá bán >= $35'}.\n"
        f"Không trùng các domain đã có sau: {', '.join(existing_domains[:80])}"
    )
    raw = call_llm_json(provider, api_key, sys_prompt, user_prompt, enable_web_search=(provider == "gemini"))
    return raw.get("candidates") or []
