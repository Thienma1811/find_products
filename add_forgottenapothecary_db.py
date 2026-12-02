# -*- coding: utf-8 -*-
"""
Idempotent DB Importer & Sync for `https://www.forgottenapothecarybook.com/` (`id=79`)
and calibrated updates for ecosystem sibling `forgottenhomeapothecary.com` (`id=15`).

Uses verified 7-Agent Squad findings (Workers 1–6, 2026-12-01/02):
- Operator: SC GLOBAL BROTHER SRL (Bucharest, Romania) via Checkout Champ WebBuilder v2
- Live Meta Ad Library: ~190 active US (~200 ALL / ~4,500 cumulative since Jul 2026)
- Live Google Ads Transparency (`AR09092908660027293697`): 42 ads US (53 Anywhere) on
  forgottenapothecarybook.com; 35 ads US (36 Anywhere) on forgottenhomeapothecary.com
- Live US GKP (Nov 2025 – Oct 2026): 8 keywords totaling 43,360/mo (-33% to -80% YoY)
- Copyright & Risk Verdict: NO-GO for direct cloning / Google Ads Healthcare + Bridge + IP bans;
  pivot strictly to Clean-Room PD <=1930 (Culpeper 1813/1814, King's 1898/1905, Sturtevant 1919)
  in Wave 3 without medical claims.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from adams_hunter import compute_adams_similarity
from ai_brain import build_baseline_analysis
from copyright_checker import inspect_copyright_status

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = BASE_DIR / "data" / "hunter_master.db"

FORGOTTEN_APOTHECARY_BOOK_SLUG = "forgotten-apothecary-book"

FORGOTTEN_APOTHECARY_BOOK_KEYWORDS: list[tuple[str, str, int, float, str]] = [
    ("forgotten home apothecary", "GKP Thật US (Brand Chính · $0.26–$1.82 · -80% YoY)", 14800, 1.04, "US"),
    ("apothecary book", "GKP Thật US (Cụm Rộng · $0.21–$0.98 · -33% YoY)", 8100, 0.60, "US"),
    ("forgotten home apothecary book", "GKP Thật US (Brand + Book · $0.22–$1.29 · -76% YoY)", 5400, 0.76, "US"),
    ("herbal remedies book", "GKP Thật US (Generic · $0.22–$2.45 · -33% YoY)", 5400, 1.34, "US"),
    ("medicinal herbs book", "GKP Thật US (Generic · $0.22–$2.45 · -33% YoY)", 5400, 1.34, "US"),
    ("the lost book of herbal remedies", "GKP Thật US (Cùng hãng Global Brother · $0.18–$0.89)", 2900, 0.54, "US"),
    ("forgotten apothecary", "GKP Thật US (Brand Ngắn · $0.25–$1.60 · -64% YoY)", 880, 0.93, "US"),
    ("forgotten apothecary book", "GKP Thật US (Tên Domain · $0.23–$1.26 · +23% YoY)", 480, 0.75, "US"),
]

FORGOTTEN_APOTHECARY_BOOK_RECORD: dict[str, Any] = {
    "slug": FORGOTTEN_APOTHECARY_BOOK_SLUG,
    "title": "The Forgotten Home Apothecary — Phễu Checkout Champ Chính Hãng (NO-GO Google Ads)",
    "author": "SC GLOBAL BROTHER SRL (Romania) · Tác giả sống Dr. Nicole Apelian & bút danh Claude Davis · RDAP 26/02/2026",
    "pub_year": "2024 (Sách) / 2026 (Phễu web)",
    "niche": "Thảo dược & Y học tự nhiên",
    "product_form": "hybrid_physical_dominant",
    "format_type": "hybrid",
    "format_label": "Sách in 288tr + 4 Bonus (~$12.50 Landed)",
    "physical_strength_note": (
        "Sách bìa mềm màu 288 trang (250 phương thuốc) giá $37.00 + $9.99 ship = $46.99 (2x $68.54 / 3x $88.23 Free Ship) "
        "+ 4 bonus số (host askaprepper.com). Chạy trên Checkout Champ WebBuilder v2 (campaign=121, Adyen/PayPal/Klarna) "
        "với cây 1-click OTO $79 -> $39 -> $68/$49 -> $57 năm đầu ($96/năm gia hạn), Downsell $29. Landed COGS in offset+Media Mail "
        "thực tế ~$12.50/cuốn (POD màu $15.34–$31.04) -> Google Search CAC $57.78 làm lỗ -$22.46 đến -$28.71/đơn."
    ),
    "unit_cost_est": 12.50,
    "cost_tier": "low",
    "sale_price": 37.00,
    "max_bundle_price": 88.23,
    "target_aov": 54.00,
    "is_one_product": 1,
    "sku_count": 1,
    "store_type": "1 Sản phẩm (3 gói 1x/2x/3x)",
    "store_scope": "one_product_strict",
    "source_origin": "live_audit_7agent",
    "volume_source": "gkp_csv",
    "similarweb_monthly_visits": 28000,
    "copyright_status": (
        "CÓ BẢN QUYỀN HIỆN ĐẠI (2024–2026 · NO-GO). Tác giả sống Dr. Nicole Apelian (Life+70) & bút danh Claude Davis; "
        "USPTO #7,943,781 & #8,065,574, Hải quan CBP COP 25-00391, USCO TXu 2-445-163 & kiện liên bang Mỹ. "
        "Chạy Google Ads trực diện bị chặn 4 lớp (Healthcare Unapproved Substances, Scarcity/Gạch giá Misrepresentation, "
        "GMC Shopping cấm 4 PDF/Video bonus, Bridge Page ban). Chỉ tham chiếu làm phễu; nếu đánh Đợt 3 phải làm "
        "Clean-Room PD <=1930 (Culpeper 1813/1814, King's 1898/1905, Sturtevant 1919 — tránh Grieve 1931 tới 01/01/2027)."
    ),
    "image_url": "https://images.checkoutchamp.com/global_brother/campaignProduct4571.png",
    "competitor_domain": "forgottenapothecarybook.com",
    "other_competitors": "forgottenhomeapothecary.com, apothecaryguide.com, thelostbookofremedies.org, theplantbook.com",
    "fb_brand_query": "Forgotten Home Apothecary",
    "fb_ads_status": "~190 Ads US Active (~200 ALL / ~4,500 lịch sử từ 07/2026 · Pixel 725826429670873 · Page EN & DE)",
    "gads_ar_id": "AR09092908660027293697",
    "gads_advertiser": "SC GLOBAL BROTHER SRL",
    "google_search_ads": "42 mẫu US Live / 53 Global (Video Discover/YouTube & Search qua /offer)",
    "google_shopping_ads": "Kèo này GMC Shopping rủi ro cực cao (bị bot quét Unapproved Substances + 4 PDF/Video Bonus)",
    "shopping_price": "$37.00 (+ $9.99 ship = $46.99) | 2x $68.54 | 3x $88.23",
    "est_monthly_revenue": "$25,000 – $65,000/th (nhánh CheckoutChamp; cả hệ sinh thái Global Brother $180K–$350K)",
    "primary_market": "US (~76.5% traffic), UK (~10%), DE, CA",
    "total_volume": 43360,
    "avg_cpc": 0.91,
    "win_score": 45,
    "upsell_blueprint": (
        "Cây phễu thật đối thủ (/index.js): FE 1x $37+$9.99 / 2x $68.54 / 3x $88.23 (0 bump trước checkout) -> "
        "OTO1 Library 14 PDF $79 -> OTO2 Academy Video $39 -> OTO3 $68/$49 -> OTO4 Masterpass $57 năm đầu (gia hạn $96/năm) -> "
        "Downsell $29. PHÁN QUYẾT CHO ANH DŨNG IU: NO-GO chạy trực tiếp. Nếu làm Clean-Room Đợt 3 -> đổi sang Poster/Field Guide "
        "PD <=1930 (Culpeper 1814 / Sturtevant 1919) hộp vuông 21.5\" ($0 phụ thu USPS), xóa 100% từ chữa bệnh & gắn ISBN-13 riêng."
    ),
    "local_site_path": "",
    "local_preview_url": "",
    "copyright_tier": "copyrighted_modern",
    "pub_year_num": 2024,
    "copyright_badge_label": "Có Bản Quyền (2024)",
    "is_starred": 0,
    "priority_rank": 99,
    "launch_wave": "Đợt 3",
    "usps_tube_surcharge": 0,
}

# Verified live refresh for id=15 (forgottenhomeapothecary.com) so side-by-side comparison matches W2 & W6 audit
ID15_VERIFIED_UPDATE: dict[str, Any] = {
    "total_volume": 39100,
    "avg_cpc": 1.01,
    "volume_source": "gkp_csv",
    "fb_ads_status": "0 Ads Active trực tiếp (Global Brother dồn ~190 Meta US Ads sang forgottenapothecarybook.com)",
    "gads_ar_id": "AR09092908660027293697",
    "gads_advertiser": "SC GLOBAL BROTHER SRL",
    "google_search_ads": "35 mẫu US Live / 36 Global (/gg-quiz · chung AR09092908660027293697)",
    "est_monthly_revenue": "$14,700 – $47,400/th (Direct Domain ~10.9K–19.5K visits; cả hệ sinh thái ~$180K–$350K)",
    "similarweb_monthly_visits": 14100,
    "win_score": 48,
    "keywords": [
        ("forgotten home apothecary", "GKP Thật US (Brand · $0.26–$1.82 · -80% YoY)", 14800, 1.04, "US"),
        ("apothecary book", "GKP Thật US (Cụm Rộng · $0.21–$0.98 · -33% YoY)", 8100, 0.60, "US"),
        ("forgotten home apothecary book", "GKP Thật US (Brand + Book · $0.22–$1.29 · -76% YoY)", 5400, 0.76, "US"),
        ("herbal remedies book", "GKP Thật US (Generic · $0.22–$2.45 · -33% YoY)", 5400, 1.34, "US"),
        ("medicinal herbs book", "GKP Thật US (Generic · $0.22–$2.45 · -33% YoY)", 5400, 1.34, "US"),
    ],
}


def build_audited_analysis_json(cand: dict[str, Any]) -> str:
    """Builds accurate 8-layer Drawer analysis incorporating the audited NO-GO Google Ads verdict."""
    base = build_baseline_analysis(cand)
    base["strengths"] = [
        "Là phễu trả phí chính hãng Checkout Champ WebBuilder v2 của GLOBAL BROTHER SRL (~190 Meta US Ads đang chạy & ~4,500 mẫu lịch sử; 42 Google Ads US dưới AR09092908660027293697).",
        "Cơ cấu backend OTO cực mạnh bù chi phí Social Ads: FE $37+$9.99 ($46.99) -> 2x $68.54 / 3x $88.23 -> OTO1 $79 -> OTO2 $39 -> OTO3 $68/$49 -> OTO4 Masterpass $57 năm đầu (gia hạn $96/năm).",
        "8 từ khoá GKP Hoa Kỳ thật đạt 43,360 lượt/tháng, chứng minh nhận diện thương hiệu trên Social/YouTube kéo Search mạnh (dù brand chính đang giảm -76% đến -80% YoY).",
        "Phễu giữ khách đọc lâu (avg ~07:13 trên hệ sinh thái gốc), chứng minh ngách Thảo dược gia đình Mỹ vẫn có cầu lớn nếu làm đúng kênh & đúng sản phẩm.",
    ]
    base["weaknesses_and_attack"] = [
        "ĐÂM ĐẦU VÀO TƯỜNG TRÊN GOOGLE SEARCH THUẦN: Landed COGS in offset+Media Mail 288 trang là ~$12.50/đơn (POD màu $15.34–$31.04), hoàn giữ sách ~8% -> Max CPA chỉ $29.07–$35.31 trong khi CAC Search ($0.80–$1.80, high bid tới $2.45) là ~$57.78 => Lỗ ròng -$22.46 đến -$28.71/đơn!",
        "KHÓA TÀI KHOẢN 4 TẦNG GOOGLE ADS/GMC: Trang live có tên giả thuốc ('Amish Amoxicillin', 'Nature's Aspirin', 'Clot-Dissolving Syrup'), trị bệnh ('early-stage diabetes', 'High blood pressure'), fake timer 50m/scarcity + 4 bonus PDF/Video vi phạm GMC Shopping.",
        "HƯỚNG TẤN CÔNG ĐÚNG CHO ANH DŨNG IU (ĐỢT 3): Không clone sách này! Chuyển sang Clean-Room PD <=1930 (Culpeper 1813/1814, King's 1898/1905, Sturtevant 1919) đóng gói Botanical Wall Chart 18\"×24\" hộp vuông 21.5\" ($0 phụ thu USPS, Max CPA $38.39), xóa sạch 100% từ y tế chữa bệnh.",
    ]
    base["ad_platforms"] = {
        "google_search": "KHÔNG KHUYẾN NGHỊ CHẠY TRỰC DIỆN: Bid cao $1.26–$2.45, cạnh tranh trực diện Amazon/Walmart & chính chủ Global Brother, lỗ đơn vị -$22 đến -$28/đơn trừ phi có OTO + continuity.",
        "google_shopping": "DỄ CHẾT GMC NHẤT: Bot Google quét nhầm thực phẩm chức năng chưa duyệt (Unapproved Substances) và từ chối vì kẹp 4 bonus Video/PDF. Muốn chạy Shopping phải bán bản Clean-Room PD vật lý sạch + ISBN-13 riêng.",
        "meta_fb_ig": "Kênh sống chính của đối thủ (~190 US active ads trên Page EN/DE), dùng video hook ngắn 20–49s đẩy vào VSL Checkout Champ và chấp nhận rủi ro xoay page/tài khoản.",
        "tiktok_reels": "Bị seller in lậu trên TikTok Shop phá giá rẻ; chỉ thích hợp quay video mỹ thuật đồ hoạ nếu đánh bản Botanical Wall Chart PD <=1930.",
        "youtube_vsl_affiliate": "Global Brother chạy hàng loạt Discover/YouTube VSL ads (`AR09092908660027293697`) và phân phối affiliate 50–75% qua ClickBank/Digistore24 — Google Ads cấm affiliate làm bridge page mỏng trỏ hop.",
    }
    base["copyright_and_risk"] = (
        "【NO-GO TUYỆT ĐỐI CHO CLONE / CHẠY TRỰC TIẾP】 Sách in 10/2024 của tác giả sống Dr. Nicole Apelian (Life+70) & bút danh doanh nghiệp Claude Davis (GLOBAL BROTHER SRL); "
        "bảo hộ chặt bởi USPTO Reg. #7,943,781 & #8,065,574, Hải quan CBP COP 25-00391, USCO TXu 2-445-163 & các vụ kiện liên bang Mỹ. "
        "Clean-Room Đợt 3 bắt buộc dùng tác phẩm <=1930 (Culpeper 1813/1814, King's 1898/1905, Sturtevant 1919; chú ý Maud Grieve 1931 đến 01/01/2027 mới hết hạn tại Mỹ) "
        "và bỏ 100% cam kết trị bệnh trên ads/landing page."
    )
    return json.dumps(base, ensure_ascii=False)


def upsert_forgottenapothecary_book(db_path: Path = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Idempotently inserts/updates forgottenapothecarybook.com and syncs id=15 live GKP/GAds data."""
    if not db_path.exists():
        raise FileNotFoundError(f"Database not found: {db_path}")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        before_count = conn.execute("SELECT COUNT(*) FROM candidates").fetchone()[0]

        rec = dict(FORGOTTEN_APOTHECARY_BOOK_RECORD)
        sim_score, _ = compute_adams_similarity(rec)
        rec["adams_similarity_score"] = int(sim_score)
        cp_info = inspect_copyright_status(rec, fetch_live=False)
        rec["copyright_tier"] = cp_info["copyright_tier"]
        rec["pub_year_num"] = int(rec.get("pub_year_num") or cp_info["pub_year_num"] or 2024)
        rec["copyright_badge_label"] = cp_info["copyright_badge_label"]
        rec["analysis_json"] = build_audited_analysis_json(rec)

        existing = conn.execute(
            "SELECT id FROM candidates WHERE slug = ? OR lower(competitor_domain) = ?",
            (FORGOTTEN_APOTHECARY_BOOK_SLUG, "forgottenapothecarybook.com"),
        ).fetchone()

        if existing:
            cid = int(existing["id"])
            cols = [k for k in rec.keys()]
            assigns = ", ".join(f"{k} = ?" for k in cols)
            conn.execute(f"UPDATE candidates SET {assigns} WHERE id = ?", [rec[k] for k in cols] + [cid])
            action = "updated"
        else:
            cols = [k for k in rec.keys()]
            placeholders = ", ".join("?" for _ in cols)
            col_names = ", ".join(cols)
            cur = conn.execute(
                f"INSERT INTO candidates ({col_names}) VALUES ({placeholders})",
                [rec[k] for k in cols],
            )
            cid = int(cur.lastrowid)
            action = "inserted"

        conn.execute("DELETE FROM keywords WHERE candidate_id = ?", (cid,))
        for kw_text, kw_type, vol, cpc, market in FORGOTTEN_APOTHECARY_BOOK_KEYWORDS:
            conn.execute(
                "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
                (cid, kw_text, kw_type, int(vol), float(cpc), market),
            )

        # Also refresh sibling id=15 (forgottenhomeapothecary.com) with live W2/W6 truth
        row15 = conn.execute("SELECT * FROM candidates WHERE id = 15").fetchone()
        if row15:
            d15 = dict(row15)
            for k, v in ID15_VERIFIED_UPDATE.items():
                if k != "keywords":
                    d15[k] = v
            refreshed15 = build_baseline_analysis(d15)
            refreshed15["copyright_and_risk"] = (
                "【CHỨNG MINH CÓ BẢN QUYỀN HIỆN ĐẠI — KHÔNG CHẠY TRỰC TIẾP】 Trang gốc của GLOBAL BROTHER SRL "
                "(35 Google Ads US dưới AR09092908660027293697; Meta ~190 US Ads dồn về domain phụ forgottenapothecarybook.com). "
                "GKP Mỹ thật cho cụm chính đạt 14,800/tháng (-80% YoY, không phải 33,100 như ước lượng cũ). "
                "Tuyệt đối không sao chép; chuyển sang Culpeper 1813/1814 hoặc Sturtevant 1919 PD <=1930."
            )
            conn.execute(
                """
                UPDATE candidates
                SET total_volume = ?, avg_cpc = ?, volume_source = ?, fb_ads_status = ?,
                    gads_ar_id = ?, gads_advertiser = ?, google_search_ads = ?,
                    est_monthly_revenue = ?, similarweb_monthly_visits = ?, win_score = ?,
                    analysis_json = ?
                WHERE id = 15
                """,
                (
                    ID15_VERIFIED_UPDATE["total_volume"],
                    ID15_VERIFIED_UPDATE["avg_cpc"],
                    ID15_VERIFIED_UPDATE["volume_source"],
                    ID15_VERIFIED_UPDATE["fb_ads_status"],
                    ID15_VERIFIED_UPDATE["gads_ar_id"],
                    ID15_VERIFIED_UPDATE["gads_advertiser"],
                    ID15_VERIFIED_UPDATE["google_search_ads"],
                    ID15_VERIFIED_UPDATE["est_monthly_revenue"],
                    ID15_VERIFIED_UPDATE["similarweb_monthly_visits"],
                    ID15_VERIFIED_UPDATE["win_score"],
                    json.dumps(refreshed15, ensure_ascii=False),
                ),
            )
            conn.execute("DELETE FROM keywords WHERE candidate_id = 15")
            for kw_text, kw_type, vol, cpc, market in ID15_VERIFIED_UPDATE["keywords"]:
                conn.execute(
                    "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
                    (15, kw_text, kw_type, int(vol), float(cpc), market),
                )

        after_count = conn.execute("SELECT COUNT(*) FROM candidates").fetchone()[0]
        if after_count < before_count:
            conn.rollback()
            raise RuntimeError(f"Zero-loss violation: before={before_count}, after={after_count}")

        conn.commit()
        return {
            "ok": True,
            "action": action,
            "candidate_id": cid,
            "adams_similarity_score": rec["adams_similarity_score"],
            "win_score": rec["win_score"],
            "copyright_tier": rec["copyright_tier"],
            "total_volume": rec["total_volume"],
            "keywords_inserted": len(FORGOTTEN_APOTHECARY_BOOK_KEYWORDS),
            "before_count": before_count,
            "after_count": after_count,
        }
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    res = upsert_forgottenapothecary_book(DEFAULT_DB_PATH)
    print("FORGOTTEN_APOTHECARY_BOOK_UPSERT:", json.dumps(res, ensure_ascii=False))
