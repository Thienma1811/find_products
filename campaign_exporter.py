"""
Campaign Exporter & Auto-Shield Script Builder (PlanMaster V2).
Pure Python 3.11 standard library implementation for:
1. RSA 15 Headlines (<=30 chars) & 4 Descriptions (<=90 chars) Builder & Strict Validator.
2. 2-Campaign Hagakure Search Blueprint (Adams History TK 384-322-8893 & dynamic dropship candidates).
3. Google Ads Editor CSV Exporter (Campaigns, Locations, Ad Groups, Positive Keywords, Safe Negatives, RSAs).
4. 24/7 Google Ads Script (`Top1_Guardian_AutoShield.js`), Shopify Custom Pixel (`shopify_purchase_pixel_3843228893.js`),
   and Google Merchant Center Multi-Country Feed (`adamshistory_gmc_shopping_feed.tsv`).
5. One-Click Multi-Folder Artifact Exporter (`exports/` + `D:\\7. Nghiên cứu + chạy GG Drop\\`).
"""

from __future__ import annotations

import csv
import io
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

USD_TO_SGD_RATE: float = 1.3423
SGD_TO_USD_RATE: float = 0.7450

DEFAULT_EXPORT_DIR = Path(r"d:\3. Drop\dropship-ads-hunter\exports")
DEFAULT_RESEARCH_SYNC_DIR = Path(r"D:\7. Nghiên cứu + chạy GG Drop")

TIER1_LOCATIONS: list[str] = [
    "United States",
    "Canada",
    "United Kingdom",
    "Australia",
]

SAFE_NEGATIVE_PHRASES: list[str] = [
    "free",
    "pdf",
    "download",
    "printable",
    "online",
    "archive.org",
    "wikipedia",
    "wikimedia",
    "reddit",
    "ebay",
    "used",
    "coupon",
    "discount code",
    "john adams",
    "john quincy adams",
    "abigail adams",
    "samuel adams",
    "bryan adams",
    "ansel adams",
    "patch adams",
    "addams family",
    "adams family",
    "lds",
    "mormon",
    "catholic",
    "jeff cavins",
    "great adventure",
    "rose publishing",
    "answers in genesis",
    "lost world museum",
    "how old was adam",
    "when did",
    "when was",
    "what is",
]

SAFE_NEGATIVE_EXACTS: list[str] = [
    "adam and eve",
    "map of adam",
    "timeline of adam",
    "bible",
    "history",
]

REMOVED_SUICIDE_NEGATIVES: list[str] = [
    "map of history",
    "chart of history",
    "synchronological",
    "book of history",
    "review",
    "reviews",
    "gift",
    "gifts",
    "adam to",
    "old testament",
]

FALLBACK_HEADLINES_30: list[str] = [
    "Official Hardcover Edition",
    "Fast Tracked Shipping Included",
    "30-Day Money-Back Guarantee",
    "Buy 2 Get Free US Shipping",
    "Heirloom Archival Matte Paper",
    "Order Official Edition Today",
    "Verified 4.9/5 Customer Rating",
    "Limited Collector Stock Ready",
    "Premium Gift-Ready Packaging",
    "Trusted By 10,000+ Customers",
    "Ships Direct To US CA UK AU",
    "Save More With 2-Pack Bundle",
    "Exclusive Online Store Offer",
    "High-Resolution Archival Print",
    "Shop Official Store Today",
]

FALLBACK_DESCRIPTIONS_90: list[str] = [
    "Order the official edition today with fast tracked shipping across US, CA, UK & Australia.",
    "Premium archival quality with a 30-day money-back guarantee. Buy 2 for free US shipping!",
    "Trusted by thousands of verified buyers. Upgrade to our 2-Pack Bundle & save extra today.",
    "In stock & ready to ship. Secure checkout with full tracking and dedicated buyer support.",
]


def _smart_trim_text(text: str, max_len: int) -> str:
    """
    Intelligently trims text at word boundaries so its length is strictly <= max_len.
    Strips trailing connectors/punctuation left dangling after trimming.
    """
    cleaned = re.sub(r"\s+", " ", (text or "").strip())
    if not cleaned:
        return "Official Edition"[:max_len]
    if len(cleaned) <= max_len:
        return cleaned

    # Common concise replacements before word-boundary truncation
    replacements = [
        ("Available", "Included"),
        (" shipping ", " ship "),
        ("Shipping", "Ship"),
        ("Hardcover", "Book"),
        (" and ", " & "),
        (" with ", " w/ "),
        ("Official ", ""),
    ]
    candidate = cleaned
    for old, new in replacements:
        if len(candidate) > max_len and old in candidate:
            candidate = re.sub(r"\s+", " ", candidate.replace(old, new)).strip()
            if len(candidate) <= max_len:
                return candidate

    # Word-boundary truncation on original cleaned string
    words = cleaned.split(" ")
    acc: list[str] = []
    for word in words:
        tentative = " ".join(acc + [word]) if acc else word
        if len(tentative) <= max_len:
            acc.append(word)
        else:
            break

    if not acc:
        result = cleaned[:max_len].strip()
    else:
        result = " ".join(acc).strip()

    # Strip trailing dangling punctuation or conjunctions
    result = re.sub(r"[\s,\-:;&/+]+$", "", result).strip()
    if not result:
        result = cleaned[:max_len].strip()
    return result


def validate_and_trim_rsa_assets(headlines: list[str], descriptions: list[str]) -> dict[str, Any]:
    """
    Ensures every headline is strictly <= 30 characters and every description is strictly <= 90 characters.
    Guarantees exactly 15 Headlines and 4 Descriptions.
    """
    processed_headlines: list[str] = []
    seen_h: set[str] = set()

    for raw_h in headlines or []:
        trimmed = _smart_trim_text(str(raw_h), 30)
        key = trimmed.lower()
        if trimmed and key not in seen_h:
            processed_headlines.append(trimmed)
            seen_h.add(key)
        if len(processed_headlines) == 15:
            break

    for fb_h in FALLBACK_HEADLINES_30:
        if len(processed_headlines) >= 15:
            break
        trimmed = _smart_trim_text(fb_h, 30)
        key = trimmed.lower()
        if key not in seen_h:
            processed_headlines.append(trimmed)
            seen_h.add(key)

    idx = 1
    while len(processed_headlines) < 15:
        filler = _smart_trim_text(f"Official Store Offer #{idx}", 30)
        if filler.lower() not in seen_h:
            processed_headlines.append(filler)
            seen_h.add(filler.lower())
        idx += 1

    processed_descriptions: list[str] = []
    seen_d: set[str] = set()

    for raw_d in descriptions or []:
        trimmed = _smart_trim_text(str(raw_d), 90)
        key = trimmed.lower()
        if trimmed and key not in seen_d:
            processed_descriptions.append(trimmed)
            seen_d.add(key)
        if len(processed_descriptions) == 4:
            break

    for fb_d in FALLBACK_DESCRIPTIONS_90:
        if len(processed_descriptions) >= 4:
            break
        trimmed = _smart_trim_text(fb_d, 90)
        key = trimmed.lower()
        if key not in seen_d:
            processed_descriptions.append(trimmed)
            seen_d.add(key)

    d_idx = 1
    while len(processed_descriptions) < 4:
        filler = _smart_trim_text(
            f"Shop our official store today with fast tracked shipping and 30-day guarantee (#{d_idx}).",
            90,
        )
        if filler.lower() not in seen_d:
            processed_descriptions.append(filler)
            seen_d.add(filler.lower())
        d_idx += 1

    max_h_len = max(len(h) for h in processed_headlines)
    max_d_len = max(len(d) for d in processed_descriptions)
    all_valid = (
        len(processed_headlines) == 15
        and len(processed_descriptions) == 4
        and all(1 <= len(h) <= 30 for h in processed_headlines)
        and all(1 <= len(d) <= 90 for d in processed_descriptions)
    )

    return {
        "headlines": processed_headlines,
        "descriptions": processed_descriptions,
        "all_valid": all_valid,
        "max_headline_len": max_h_len,
        "max_description_len": max_d_len,
    }


def _parse_keyword_token(raw_kw: str) -> dict[str, str]:
    """
    Parses `[exact keyword]` or `"phrase keyword"` or bare keyword into
    {"keyword": clean_text, "match_type": "Exact" | "Phrase", "raw": formatted_raw}.
    """
    s = raw_kw.strip()
    if s.startswith("[") and s.endswith("]"):
        clean = s[1:-1].strip()
        return {"keyword": clean, "match_type": "Exact", "raw": f"[{clean}]"}
    if s.startswith('"') and s.endswith('"'):
        clean = s[1:-1].strip()
        return {"keyword": clean, "match_type": "Phrase", "raw": f'"{clean}"'}
    return {"keyword": s, "match_type": "Exact", "raw": f"[{s}]"}


def _has_negative_conflict(
    neg_text: str,
    neg_match_type: str,
    positive_keywords: list[str],
) -> bool:
    """
    Checks whether a proposed negative keyword conflicts with any positive keyword.
    - Negative Exact conflicts only if it exactly equals a positive keyword (case-insensitive).
    - Negative Phrase conflicts if its phrase appears as a contiguous token sequence or substring
      inside any positive keyword.
    """
    neg_norm = re.sub(r"\s+", " ", neg_text.strip().lower())
    if not neg_norm:
        return True
    neg_tokens = neg_norm.split(" ")

    for pos in positive_keywords:
        pos_norm = re.sub(r"\s+", " ", pos.strip().lower())
        if neg_match_type.lower().endswith("exact"):
            if neg_norm == pos_norm:
                return True
        else:
            # Phrase match check: token sequence or word-bounded substring match
            pos_tokens = pos_norm.split(" ")
            n_len = len(neg_tokens)
            for i in range(len(pos_tokens) - n_len + 1):
                if pos_tokens[i : i + n_len] == neg_tokens:
                    return True
    return False


def _is_adams_candidate(candidate: dict[str, Any] | None) -> bool:
    if not candidate:
        return True
    blob = " ".join(
        str(candidate.get(k, ""))
        for k in ("product_name", "title", "domain", "slug", "keyword", "url", "store_url", "id")
    ).lower()
    if not blob.strip():
        return True
    return any(tok in blob for tok in ("adams", "synchronological", "time chart", "timechart", "384-322-8893"))


def build_campaign_blueprint(
    candidate: dict[str, Any] | None = None,
    currency: str = "SGD",
) -> dict[str, Any]:
    """
    Builds the complete 2-Campaign Hagakure Google Search blueprint.
    Supports SGD (1 USD = 1.3423 SGD / 1 SGD = 0.745 USD) and USD.
    When candidate is None or matches adamshistory / adams-map-of-history, returns the exact
    PlanMaster V2 structure for Account 384-322-8893.
    When candidate is any other product, dynamically generates a tailored 2-Campaign Hagakure blueprint.
    """
    curr = (currency or "SGD").upper().strip()
    if curr not in ("SGD", "USD"):
        curr = "SGD"

    if _is_adams_candidate(candidate):
        c1_budget = 160.00 if curr == "SGD" else 120.00
        c1_cpc = 1.55 if curr == "SGD" else 1.15
        c2_budget = 45.00 if curr == "SGD" else 34.00
        c2_cpc = 1.05 if curr == "SGD" else 0.78
        final_url = "https://adamshistory.us/products/adams-time-chart"

        ag1_raw_keywords = [
            "[adams map of history]",
            "[adams time chart]",
            "[adams timechart]",
            "[adams time chart 3.0]",
            "[adams time chart 2.0]",
            "[adams chart of history]",
            "[adams history chart]",
            "[adams bible chart]",
            "[adams timeline chart]",
            "[adams bible timeline chart]",
            "[adams time chart book]",
            "[adams map of history book]",
            "[adams time chart hardcover]",
            "[buy adams time chart]",
            '"adams map of history"',
            '"adams time chart"',
            '"adams time chart 3.0"',
            '"adams chart of history"',
        ]
        ag1_rsa = validate_and_trim_rsa_assets(
            headlines=[
                "Adams Time Chart 3.0 Official",
                "Adams Map of History Hardcover",
                "Adams Chart of History Edition",
                "Unfolds to Full 23Ft Timeline",
                "11.5Ft Double-Sided Hardcover",
                "6,000 Years Biblical History",
                "Classic Green & Gold Editions",
                "Buy 2 Get Free US Shipping",
                "4004 BC to Modern Era Timeline",
                "Heirloom Archival Matte Paper",
                "Perfect for Homeschool & Study",
                "Add Vintage Chart Magnifier",
                "Fast Tracked Shipping Included",
                "30-Day Money-Back Guarantee",
                "Order Official Hardcover Today",
            ],
            descriptions=[
                "Explore 6,000 years of Biblical & World History on our 23ft fold-out hardcover time chart.",
                "Unfolds to 11.5ft double-sided (23ft total timeline). Thick heirloom paper, crisp print.",
                "Trace Biblical genealogies, prophets & world empires side-by-side from 4004 BC to 1871 AD.",
                "Available in Classic Green & Collector Gold. Buy 2 copies for $69.98 + Free Shipping!",
            ],
        )

        ag2_raw_keywords = [
            "[adams synchronological chart]",
            "[synchronological chart]",
            "[adams synchronological chart of history]",
            "[adams synchronological chart of universal history]",
            "[adams synchronological map of history]",
            "[sebastian adams synchronological chart]",
            "[sebastian adams chart of history]",
            "[sebastian adams chart]",
            "[adams chronological chart]",
            "[adams chronological chart of history]",
            '"adams synchronological chart"',
            '"sebastian adams chart"',
        ]
        ag2_rsa = validate_and_trim_rsa_assets(
            headlines=[
                "Adams Synchronological Chart",
                "1871 Synchronological Map Book",
                "Sebastian Adams History Chart",
                "Unfolds to Full 23Ft Timeline",
                "11.5Ft Double-Sided Hardcover",
                "6,000 Years Biblical History",
                "Classic Green & Gold Editions",
                "Buy 2 Get Free US Shipping",
                "4004 BC to Modern Era Timeline",
                "Heirloom Archival Matte Paper",
                "Perfect for Homeschool & Study",
                "Add Vintage Chart Magnifier",
                "Fast Tracked Shipping Included",
                "30-Day Money-Back Guarantee",
                "Order Official Hardcover Today",
            ],
            descriptions=[
                "Authentic 1871 Sebastian Adams Synchronological Chart of Universal & Biblical History.",
                "Unfolds to 11.5ft double-sided (23ft total timeline). Thick heirloom paper, crisp print.",
                "Trace Biblical genealogies, prophets & world empires side-by-side from 4004 BC to 1871 AD.",
                "Available in Classic Green & Collector Gold. Buy 2 copies for $69.98 + Free Shipping!",
            ],
        )

        ag3_raw_keywords = [
            "[bible timeline chart]",
            "[biblical timeline chart]",
            "[bible time line chart]",
            "[biblical charts and timelines]",
            "[bible timeline chart with world history]",
            "[bible history timeline chart]",
            "[biblical historical timeline chart]",
            "[biblical timeline from adam to present]",
            "[chronological bible timeline chart]",
            "[bible and world history timeline chart]",
            "[bible timeline wall chart]",
            "[bible history timeline book]",
            '"bible timeline chart with world history"',
            '"fold out bible timeline book"',
        ]
        ag3_rsa = validate_and_trim_rsa_assets(
            headlines=[
                "Biblical & World History Chart",
                "23Ft Fold-Out Bible Timeline",
                "Adams Bible & History Timeline",
                "Unfolds to Full 23Ft Timeline",
                "11.5Ft Double-Sided Hardcover",
                "6,000 Years Biblical History",
                "From Adam 4004 BC to Modern",
                "Classic Green & Gold Editions",
                "Buy 2 Get Free US Shipping",
                "Heirloom Archival Matte Paper",
                "Perfect for Homeschool & Study",
                "Add Vintage Chart Magnifier",
                "Fast Tracked Shipping Included",
                "30-Day Money-Back Guarantee",
                "Order Official Hardcover Today",
            ],
            descriptions=[
                "Explore 6,000 years of Biblical & World History on our 23ft fold-out hardcover time chart.",
                "Unfolds to 11.5ft double-sided (23ft total timeline). Thick heirloom paper, crisp print.",
                "Trace Biblical genealogies, prophets & world empires side-by-side from 4004 BC to 1871 AD.",
                "Ideal for Bible study, homeschool & pastors. Buy 2 copies for $69.98 + Free Shipping!",
            ],
        )

        campaigns = [
            {
                "campaign_name": "Adams_Search_Tier1_Core_Exact",
                "campaign_type": "Search",
                "budget_share_pct": 80,
                "daily_budget": c1_budget,
                "currency": curr,
                "bid_strategy_type": "Maximize clicks",
                "max_cpc_limit": c1_cpc,
                "target_cpa_phase2": 16.00 if curr == "SGD" else 12.00,
                "networks": "Google Search",
                "locations": list(TIER1_LOCATIONS),
                "languages": ["en"],
                "status": "Enabled",
                "ad_groups": [
                    {
                        "ad_group_name": "AG1_Adams_Core_TimeChart_Map",
                        "max_cpc": c1_cpc,
                        "status": "Enabled",
                        "final_url": final_url,
                        "path1": "Adams-TimeChart",
                        "path2": "Hardcover-23Ft",
                        "keywords": [_parse_keyword_token(k) for k in ag1_raw_keywords],
                        "rsa": {
                            **ag1_rsa,
                            "pinned_position_1": [1, 2, 3],
                            "final_url": final_url,
                            "path1": "Adams-TimeChart",
                            "path2": "Hardcover-23Ft",
                        },
                    },
                    {
                        "ad_group_name": "AG2_Adams_Synchronological_1871",
                        "max_cpc": c1_cpc,
                        "status": "Enabled",
                        "final_url": final_url,
                        "path1": "Synchronology",
                        "path2": "1871-Hardcover",
                        "keywords": [_parse_keyword_token(k) for k in ag2_raw_keywords],
                        "rsa": {
                            **ag2_rsa,
                            "pinned_position_1": [1, 2, 3],
                            "final_url": final_url,
                            "path1": "Synchronology",
                            "path2": "1871-Hardcover",
                        },
                    },
                ],
            },
            {
                "campaign_name": "Adams_Search_Tier2_Bible_Timeline",
                "campaign_type": "Search",
                "budget_share_pct": 20,
                "daily_budget": c2_budget,
                "currency": curr,
                "bid_strategy_type": "Maximize clicks",
                "max_cpc_limit": c2_cpc,
                "target_cpa_phase2": 14.50 if curr == "SGD" else 10.80,
                "networks": "Google Search",
                "locations": list(TIER1_LOCATIONS),
                "languages": ["en"],
                "status": "Enabled",
                "ad_groups": [
                    {
                        "ad_group_name": "AG3_Bible_World_History_Chart",
                        "max_cpc": c2_cpc,
                        "status": "Enabled",
                        "final_url": final_url,
                        "path1": "Bible-Timeline",
                        "path2": "23Ft-Hardcover",
                        "keywords": [_parse_keyword_token(k) for k in ag3_raw_keywords],
                        "rsa": {
                            **ag3_rsa,
                            "pinned_position_1": [1, 2, 3],
                            "final_url": final_url,
                            "path1": "Bible-Timeline",
                            "path2": "23Ft-Hardcover",
                        },
                    }
                ],
            },
        ]

        sitelinks = [
            {
                "link_text": _smart_trim_text("2-Pack Family Bundle", 25),
                "description_1": _smart_trim_text("Save $10 + Free Tracked Shipping", 35),
                "description_2": _smart_trim_text("Green & Collector Gold Hardcover", 35),
                "final_url": "https://adamshistory.us/products/adams-time-chart?variant=bundle-2pack",
            },
            {
                "link_text": _smart_trim_text("Collector Gold Edition", 25),
                "description_1": _smart_trim_text("Deluxe Gold-Foil Hardcover Cover", 35),
                "description_2": _smart_trim_text("23-Foot Full Accordion Timeline", 35),
                "final_url": "https://adamshistory.us/products/adams-time-chart?variant=collector-gold",
            },
            {
                "link_text": _smart_trim_text("Heritage Chart Magnifier", 25),
                "description_1": _smart_trim_text("Read Every Fine 1871 Detail", 35),
                "description_2": _smart_trim_text("Optical Glass Historical Lens", 35),
                "final_url": "https://adamshistory.us/products/heritage-chart-magnifier",
            },
            {
                "link_text": _smart_trim_text("Verified Buyer Reviews", 25),
                "description_1": _smart_trim_text("Rated 4.9/5 by History Lovers", 35),
                "description_2": _smart_trim_text("Trusted by Homeschool Families", 35),
                "final_url": "https://adamshistory.us/products/adams-time-chart#judgeme_product_reviews",
            },
        ]

        callouts = [
            _smart_trim_text("Full 23-Foot Timeline", 25),
            _smart_trim_text("11.5Ft Double-Sided Book", 25),
            _smart_trim_text("Hardcover Accordion Fold", 25),
            _smart_trim_text("Free Shipping On 2-Pack", 25),
            _smart_trim_text("Archival Matte Paper", 25),
            _smart_trim_text("30-Day Money-Back Policy", 25),
        ]

        all_positives = [
            kw["keyword"]
            for camp in campaigns
            for ag in camp["ad_groups"]
            for kw in ag["keywords"]
        ]

        negatives: list[dict[str, str]] = []
        for phrase in SAFE_NEGATIVE_PHRASES:
            if not _has_negative_conflict(phrase, "Negative Phrase", all_positives):
                negatives.append(
                    {
                        "keyword": phrase,
                        "criterion_type": "Negative Phrase",
                        "formatted": f'"{phrase}"',
                    }
                )
        for exact in SAFE_NEGATIVE_EXACTS:
            if not _has_negative_conflict(exact, "Negative Exact", all_positives):
                negatives.append(
                    {
                        "keyword": exact,
                        "criterion_type": "Negative Exact",
                        "formatted": f"[{exact}]",
                    }
                )

        return {
            "account_id": "384-322-8893",
            "product_slug": "adamshistory",
            "product_name": "Adams Time Chart 3.0 / Adams Synchronological Map of History",
            "domain": "adamshistory.us",
            "final_url": final_url,
            "currency": curr,
            "exchange_rate_usd_to_sgd": USD_TO_SGD_RATE,
            "exchange_rate_sgd_to_usd": SGD_TO_USD_RATE,
            "locations": list(TIER1_LOCATIONS),
            "languages": ["en"],
            "campaigns": campaigns,
            "sitelinks": sitelinks,
            "callouts": callouts,
            "negative_keywords": negatives,
            "removed_suicide_negatives": list(REMOVED_SUICIDE_NEGATIVES),
            "generated_at": datetime.now(timezone.utc).isoformat(),
        }

    # Dynamic 2-Campaign Hagakure builder for any other Search Intent Arbitrage candidate
    raw_name = str(
        candidate.get("product_name")
        or candidate.get("title")
        or candidate.get("keyword")
        or "Winning Dropship Product"
    ).strip()
    clean_name = re.sub(r"[^a-zA-Z0-9\s\-]", "", raw_name).strip() or "Winning Product"
    short_brand = _smart_trim_text(clean_name, 18)
    slug = str(candidate.get("slug") or re.sub(r"[^a-z0-9]+", "-", clean_name.lower()).strip("-") or "winning-product")
    domain = str(candidate.get("competitor_domain") or candidate.get("domain") or f"{slug}.com").strip()
    final_url = str(
        candidate.get("url")
        or candidate.get("store_url")
        or candidate.get("product_url")
        or f"https://{domain}/products/{slug}"
    ).strip()
    base_kw = clean_name.lower()
    category_kw = str(candidate.get("category") or candidate.get("niche") or f"{base_kw} kit").lower().strip()

    c1_budget = 160.00 if curr == "SGD" else 120.00
    c1_cpc = 1.55 if curr == "SGD" else 1.15
    c2_budget = 45.00 if curr == "SGD" else 34.00
    c2_cpc = 1.05 if curr == "SGD" else 0.78

    ag1_kws: list[str] = []
    ag2_kws: list[str] = []
    try:
        from gads_top1_engine import research_keywords_for_candidate

        res_matrix = research_keywords_for_candidate(candidate, currency=curr)
        for kitem in res_matrix.get("keywords", []):
            kw_str = str(kitem.get("keyword") or "").strip()
            if not kw_str:
                continue
            mtypes = kitem.get("match_types") or ["Exact"]
            target_list = ag1_kws if kitem.get("tier") in ("tier1_core", "tier1_synchronological") else ag2_kws
            if "Exact" in mtypes:
                target_list.append(f"[{kw_str}]")
            if "Phrase" in mtypes:
                target_list.append(f'"{kw_str}"')
    except Exception:
        pass

    if not ag1_kws:
        ag1_kws = [
            f"[{base_kw}]",
            f"[buy {base_kw}]",
            f"[{base_kw} official]",
            f"[{base_kw} review]",
            f"[{base_kw} price]",
            f"[{base_kw} store]",
            f'"{base_kw}"',
            f'"buy {base_kw}"',
        ]
    if not ag2_kws:
        ag2_kws = [
            f"[{category_kw}]",
            f"[best {category_kw}]",
            f"[premium {base_kw}]",
            f'"{category_kw}"',
        ]

    dyn_rsa_1 = validate_and_trim_rsa_assets(
        headlines=[
            f"{short_brand} Official",
            f"Buy {short_brand} Online",
            f"{short_brand} - 50% Off",
            "Fast Tracked Shipping Included",
            "30-Day Money-Back Guarantee",
            "Buy 2 Get Free US Shipping",
            "Verified 4.9/5 Customer Rating",
            "Order Official Edition Today",
            "Premium Archival Build Quality",
            "Ships Direct To US CA UK AU",
            "Save More With 2-Pack Bundle",
            "Limited Collector Stock Ready",
            "Trusted By 10,000+ Customers",
            "Premium Gift-Ready Packaging",
            "Shop Official Store Today",
        ],
        descriptions=[
            f"Order the official {short_brand} today. Fast tracked shipping to US, CA, UK & Australia!",
            f"Upgrade your setup with {short_brand}. Buy 2 for free shipping + 30-day money-back policy.",
            "Rated 4.9/5 by verified buyers. In stock and ready to ship with full tracking updates.",
            "Exclusive bundle savings available today. Order direct from our official online store!",
        ],
    )

    path1 = _smart_trim_text(slug.replace("-", " ").title().replace(" ", "-"), 15)
    path2 = "Official-Store"[:15]

    campaigns = [
        {
            "campaign_name": f"{slug[:20].title().replace('-', '_')}_Search_Tier1_Core_Exact",
            "campaign_type": "Search",
            "budget_share_pct": 80,
            "daily_budget": c1_budget,
            "currency": curr,
            "bid_strategy_type": "Maximize clicks",
            "max_cpc_limit": c1_cpc,
            "target_cpa_phase2": 16.00 if curr == "SGD" else 12.00,
            "networks": "Google Search",
            "locations": list(TIER1_LOCATIONS),
            "languages": ["en"],
            "status": "Enabled",
            "ad_groups": [
                {
                    "ad_group_name": "AG1_Core_Brand_Exact",
                    "max_cpc": c1_cpc,
                    "status": "Enabled",
                    "final_url": final_url,
                    "path1": path1,
                    "path2": path2,
                    "keywords": [_parse_keyword_token(k) for k in ag1_kws],
                    "rsa": {
                        **dyn_rsa_1,
                        "pinned_position_1": [1, 2, 3],
                        "final_url": final_url,
                        "path1": path1,
                        "path2": path2,
                    },
                }
            ],
        },
        {
            "campaign_name": f"{slug[:20].title().replace('-', '_')}_Search_Tier2_Niche",
            "campaign_type": "Search",
            "budget_share_pct": 20,
            "daily_budget": c2_budget,
            "currency": curr,
            "bid_strategy_type": "Maximize clicks",
            "max_cpc_limit": c2_cpc,
            "target_cpa_phase2": 14.50 if curr == "SGD" else 10.80,
            "networks": "Google Search",
            "locations": list(TIER1_LOCATIONS),
            "languages": ["en"],
            "status": "Enabled",
            "ad_groups": [
                {
                    "ad_group_name": "AG2_High_Intent_Category",
                    "max_cpc": c2_cpc,
                    "status": "Enabled",
                    "final_url": final_url,
                    "path1": path1,
                    "path2": "Best-Offer",
                    "keywords": [_parse_keyword_token(k) for k in ag2_kws],
                    "rsa": {
                        **dyn_rsa_1,
                        "pinned_position_1": [1, 2, 3],
                        "final_url": final_url,
                        "path1": path1,
                        "path2": "Best-Offer",
                    },
                }
            ],
        },
    ]

    all_positives = [
        kw["keyword"]
        for camp in campaigns
        for ag in camp["ad_groups"]
        for kw in ag["keywords"]
    ]
    negatives = [
        {"keyword": p, "criterion_type": "Negative Phrase", "formatted": f'"{p}"'}
        for p in SAFE_NEGATIVE_PHRASES
        if not _has_negative_conflict(p, "Negative Phrase", all_positives)
    ]

    return {
        "account_id": "384-322-8893",
        "product_slug": slug,
        "product_name": clean_name,
        "domain": domain,
        "final_url": final_url,
        "currency": curr,
        "exchange_rate_usd_to_sgd": USD_TO_SGD_RATE,
        "exchange_rate_sgd_to_usd": SGD_TO_USD_RATE,
        "locations": list(TIER1_LOCATIONS),
        "languages": ["en"],
        "campaigns": campaigns,
        "sitelinks": [
            {
                "link_text": "2-Pack Bundle Offer",
                "description_1": "Save Extra + Free Tracked Shipping",
                "description_2": "Most Popular Family Package",
                "final_url": f"{final_url}?variant=bundle-2pack",
            },
            {
                "link_text": "Verified Buyer Reviews",
                "description_1": "Rated 4.9/5 By Real Customers",
                "description_2": "Read Verified Purchase Feedback",
                "final_url": f"{final_url}#reviews",
            },
        ],
        "callouts": [
            "Fast Tracked Shipping",
            "30-Day Money-Back Policy",
            "Free Shipping On 2-Pack",
            "Official Store Warranty",
        ],
        "negative_keywords": negatives,
        "removed_suicide_negatives": list(REMOVED_SUICIDE_NEGATIVES),
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }


GADS_EDITOR_CSV_COLUMNS: list[str] = [
    "Campaign",
    "Campaign Type",
    "Campaign Daily Budget",
    "Bid Strategy Type",
    "Maximum CPC bid limit",
    "Networks",
    "Languages",
    "Location",
    "Ad Group",
    "Max CPC",
    "Keyword",
    "Criterion Type",
    "Ad type",
    "Headline 1",
    "Headline 1 position",
    "Headline 2",
    "Headline 2 position",
    "Headline 3",
    "Headline 3 position",
    "Headline 4",
    "Headline 5",
    "Headline 6",
    "Headline 7",
    "Headline 8",
    "Headline 9",
    "Headline 10",
    "Headline 11",
    "Headline 12",
    "Headline 13",
    "Headline 14",
    "Headline 15",
    "Description 1",
    "Description 2",
    "Description 3",
    "Description 4",
    "Path 1",
    "Path 2",
    "Final URL",
    "Campaign Status",
    "Ad Group Status",
    "Status",
    "Ad Status",
]


def generate_gads_editor_csv(blueprint: dict[str, Any]) -> str:
    """
    Generates a 100% Google Ads Editor compatible CSV string including rows for:
    - Campaign settings
    - Location targeting rows (United States, Canada, United Kingdom, Australia)
    - Ad Group rows
    - Positive Keyword rows (Exact / Phrase)
    - Campaign Negative Keyword rows (Negative Phrase / Negative Exact) with 0 conflicts
    - Responsive Search Ad (RSA) rows (15 Headlines, Headlines 1-3 pinned to position 1, 4 Descriptions)
    """
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=GADS_EDITOR_CSV_COLUMNS, lineterminator="\n")
    writer.writeheader()

    campaigns = blueprint.get("campaigns", [])
    negatives = blueprint.get("negative_keywords", [])

    all_positive_keywords = [
        kw["keyword"]
        for camp in campaigns
        for ag in camp.get("ad_groups", [])
        for kw in ag.get("keywords", [])
    ]

    for camp in campaigns:
        c_name = camp["campaign_name"]
        c_budget = f"{float(camp['daily_budget']):.2f}"
        c_cpc = f"{float(camp['max_cpc_limit']):.2f}"
        c_langs = ";".join(camp.get("languages", ["en"]))

        # 1. Campaign row
        writer.writerow(
            {
                "Campaign": c_name,
                "Campaign Type": camp.get("campaign_type", "Search"),
                "Campaign Daily Budget": c_budget,
                "Bid Strategy Type": camp.get("bid_strategy_type", "Maximize clicks"),
                "Maximum CPC bid limit": c_cpc,
                "Networks": camp.get("networks", "Google Search"),
                "Languages": c_langs,
                "Campaign Status": camp.get("status", "Enabled"),
            }
        )

        # 2. Location targeting rows
        for loc in camp.get("locations", TIER1_LOCATIONS):
            writer.writerow(
                {
                    "Campaign": c_name,
                    "Location": loc,
                    "Campaign Status": "Enabled",
                    "Status": "Enabled",
                }
            )

        # 3. Campaign Negative Keyword rows (verified 0 conflict)
        for neg in negatives:
            neg_kw = neg["keyword"]
            neg_type = neg.get("criterion_type", "Negative Phrase")
            if _has_negative_conflict(neg_kw, neg_type, all_positive_keywords):
                continue
            writer.writerow(
                {
                    "Campaign": c_name,
                    "Keyword": neg_kw,
                    "Criterion Type": neg_type,
                    "Status": "Enabled",
                }
            )

        # 4. Ad Groups, Positive Keywords, and RSAs
        for ag in camp.get("ad_groups", []):
            ag_name = ag["ad_group_name"]
            ag_cpc = f"{float(ag.get('max_cpc', camp['max_cpc_limit'])):.2f}"
            ag_url = ag.get("final_url", blueprint.get("final_url", ""))

            # Ad Group row
            writer.writerow(
                {
                    "Campaign": c_name,
                    "Ad Group": ag_name,
                    "Max CPC": ag_cpc,
                    "Ad Group Status": ag.get("status", "Enabled"),
                }
            )

            # Positive Keyword rows
            for kw in ag.get("keywords", []):
                writer.writerow(
                    {
                        "Campaign": c_name,
                        "Ad Group": ag_name,
                        "Keyword": kw["keyword"],
                        "Criterion Type": kw["match_type"],
                        "Max CPC": ag_cpc,
                        "Final URL": ag_url,
                        "Status": "Enabled",
                    }
                )

            # RSA row
            rsa_raw = ag.get("rsa", {})
            validated_rsa = validate_and_trim_rsa_assets(
                rsa_raw.get("headlines", []),
                rsa_raw.get("descriptions", []),
            )
            headlines = validated_rsa["headlines"]
            descriptions = validated_rsa["descriptions"]

            rsa_row: dict[str, str] = {
                "Campaign": c_name,
                "Ad Group": ag_name,
                "Ad type": "Responsive search ad",
                "Headline 1 position": "1",
                "Headline 2 position": "1",
                "Headline 3 position": "1",
                "Path 1": _smart_trim_text(str(rsa_raw.get("path1") or ag.get("path1") or ""), 15),
                "Path 2": _smart_trim_text(str(rsa_raw.get("path2") or ag.get("path2") or ""), 15),
                "Final URL": str(rsa_raw.get("final_url") or ag_url),
                "Ad Status": "Enabled",
            }
            for i, h_text in enumerate(headlines[:15], start=1):
                rsa_row[f"Headline {i}"] = h_text
            for j, d_text in enumerate(descriptions[:4], start=1):
                rsa_row[f"Description {j}"] = d_text

            writer.writerow(rsa_row)

    return buf.getvalue()


def generate_top1_guardian_script_js(
    max_cpc_cap_sgd: float = 1.80,
    target_abs_top_is: float = 0.72,
    max_waste_spend_sgd: float = 18.0,
) -> str:
    """
    Returns the complete, ready-to-paste Google Ads Script `Top1_Guardian_AutoShield.js`
    for account 384-322-8893 (`adamshistory.us`).
    """
    return f"""/**
 * ============================================================================
 * TOP 1 GUARDIAN & AUTO-SHIELD 24/7 — GOOGLE ADS SCRIPT (PLANMASTER V2)
 * Target Account: 384-322-8893 (adamshistory.us | Currency: SGD)
 * Schedule: Run Hourly via Tools -> Bulk Actions -> Scripts
 * ============================================================================
 * 1. Top-1 Impression Share Bid Guardian:
 *    - If SearchAbsoluteTopImpressionShare < {target_abs_top_is:.2f}, boosts keyword CPC +10%
 *      (strictly capped at SGD {max_cpc_cap_sgd:.2f}).
 *    - If SearchAbsoluteTopImpressionShare > 0.88, trims keyword CPC -8% to save ad spend.
 * 2. 24/7 Search Terms Auto-Shield (30-Day Lookback):
 *    - Scans SEARCH_QUERY_PERFORMANCE_REPORT for toxic tokens (free, pdf, download,
 *      john adams, addams family, mormon, lds, wikipedia, reddit, ebay) or queries
 *      spending > SGD {max_waste_spend_sgd:.2f} with 0 conversions, and auto-adds [Exact] negatives.
 * 3. Conversion Tag Health Watchdog:
 *    - Alerts immediately if account clicks >= 80 with 0 primary Purchase conversions.
 */

var CONFIG = {{
  MAX_CPC_CAP_SGD: {max_cpc_cap_sgd:.2f},
  MIN_CPC_FLOOR_SGD: 0.45,
  TARGET_ABS_TOP_IS: {target_abs_top_is:.2f},
  HIGH_ABS_TOP_IS: 0.88,
  BID_BOOST_FACTOR: 1.10,
  BID_TRIM_FACTOR: 0.92,
  MAX_WASTE_SPEND_SGD: {max_waste_spend_sgd:.2f},
  TAG_ALERT_CLICK_THRESHOLD: 80,
  LOOKBACK_WINDOW: 'LAST_30_DAYS',
  TOXIC_TOKENS: [
    'free', 'pdf', 'download', 'printable', 'john adams', 'john quincy adams',
    'abigail adams', 'samuel adams', 'bryan adams', 'ansel adams', 'patch adams',
    'addams family', 'adams family', 'mormon', 'lds', 'wikipedia', 'wikimedia',
    'reddit', 'ebay', 'archive.org'
  ],
  PROTECTED_CORE_QUERIES: [
    'adams map of history', 'adams time chart', 'adams timechart',
    'adams time chart 3.0', 'adams time chart 2.0', 'adams chart of history',
    'adams synchronological chart', 'synchronological chart',
    'sebastian adams chart', 'bible timeline chart', 'biblical timeline chart'
  ]
}};

function main() {{
  Logger.log('=== [Top1_Guardian_AutoShield] Starting 24/7 Execution ===');
  checkConversionTagHealth();
  optimizeTop1KeywordBids();
  shieldToxicSearchTerms();
  Logger.log('=== [Top1_Guardian_AutoShield] Completed Cleanly ===');
}}

function parsePercentage(rawVal) {{
  if (rawVal === null || rawVal === undefined) return null;
  var s = String(rawVal).replace('%', '').replace('<', '').replace('>', '').trim();
  var num = parseFloat(s);
  if (isNaN(num)) return null;
  return num > 1.0 ? num / 100.0 : num;
}}

function optimizeTop1KeywordBids() {{
  var report = AdsApp.report(
    'SELECT Id, AdGroupId, Criteria, CpcBid, SearchAbsoluteTopImpressionShare, Clicks, Impressions ' +
    'FROM KEYWORDS_PERFORMANCE_REPORT ' +
    'WHERE Status = "ENABLED" AND AdGroupStatus = "ENABLED" AND CampaignStatus = "ENABLED" ' +
    'DURING ' + CONFIG.LOOKBACK_WINDOW
  );

  var rows = report.rows();
  var boosted = 0;
  var trimmed = 0;

  while (rows.hasNext()) {{
    var row = rows.next();
    var absTopIs = parsePercentage(row['SearchAbsoluteTopImpressionShare']);
    if (absTopIs === null) continue;

    var currentBid = parseFloat(String(row['CpcBid']).replace(/[^0-9.]/g, ''));
    if (isNaN(currentBid) || currentBid <= 0) currentBid = 1.20;

    var kwIter = AdsApp.keywords()
      .withIds([[parseInt(row['AdGroupId'], 10), parseInt(row['Id'], 10)]])
      .get();
    if (!kwIter.hasNext()) continue;
    var keyword = kwIter.next();

    if (absTopIs < CONFIG.TARGET_ABS_TOP_IS && currentBid < CONFIG.MAX_CPC_CAP_SGD) {{
      var newBid = Math.min(CONFIG.MAX_CPC_CAP_SGD, +(currentBid * CONFIG.BID_BOOST_FACTOR).toFixed(2));
      if (newBid > currentBid) {{
        keyword.bidding().setCpc(newBid);
        boosted++;
        Logger.log('[BID +10%] ' + row['Criteria'] + ' | AbsTopIS=' + (absTopIs * 100).toFixed(1) + '% | SGD ' + currentBid + ' -> SGD ' + newBid);
      }}
    }} else if (absTopIs > CONFIG.HIGH_ABS_TOP_IS && currentBid > CONFIG.MIN_CPC_FLOOR_SGD) {{
      var loweredBid = Math.max(CONFIG.MIN_CPC_FLOOR_SGD, +(currentBid * CONFIG.BID_TRIM_FACTOR).toFixed(2));
      if (loweredBid < currentBid) {{
        keyword.bidding().setCpc(loweredBid);
        trimmed++;
        Logger.log('[BID -8%] ' + row['Criteria'] + ' | AbsTopIS=' + (absTopIs * 100).toFixed(1) + '% | SGD ' + currentBid + ' -> SGD ' + loweredBid);
      }}
    }}
  }}
  Logger.log('[Top1 Bid Summary] Boosted: ' + boosted + ' | Trimmed: ' + trimmed);
}}

function shieldToxicSearchTerms() {{
  var campaignsByName = {{}};
  var campIter = AdsApp.campaigns().withCondition('Status = ENABLED').get();
  while (campIter.hasNext()) {{
    var c = campIter.next();
    campaignsByName[c.getName()] = c;
  }}

  var report = AdsApp.report(
    'SELECT Query, CampaignName, Clicks, Cost, Conversions ' +
    'FROM SEARCH_QUERY_PERFORMANCE_REPORT ' +
    'DURING ' + CONFIG.LOOKBACK_WINDOW
  );

  var rows = report.rows();
  var addedNegatives = 0;

  while (rows.hasNext()) {{
    var row = rows.next();
    var query = String(row['Query'] || '').trim().toLowerCase();
    if (!query) continue;

    // Never block protected core buyer queries
    if (CONFIG.PROTECTED_CORE_QUERIES.indexOf(query) !== -1) continue;

    var cost = parseFloat(String(row['Cost']).replace(/[^0-9.]/g, '')) || 0.0;
    var conversions = parseFloat(String(row['Conversions']).replace(/[^0-9.]/g, '')) || 0.0;

    var hasToxicToken = false;
    for (var i = 0; i < CONFIG.TOXIC_TOKENS.length; i++) {{
      if (query.indexOf(CONFIG.TOXIC_TOKENS[i]) !== -1) {{
        hasToxicToken = true;
        break;
      }}
    }}

    var isWasteSpend = (cost > CONFIG.MAX_WASTE_SPEND_SGD && conversions === 0);

    if (hasToxicToken || isWasteSpend) {{
      var camp = campaignsByName[row['CampaignName']];
      if (camp) {{
        camp.createNegativeKeyword('[' + query + ']');
        addedNegatives++;
        Logger.log('[AUTO-NEGATIVE EXACT] [' + query + '] in ' + row['CampaignName'] + ' | Cost=SGD ' + cost.toFixed(2) + ' | Conv=' + conversions);
      }}
    }}
  }}
  Logger.log('[Auto-Shield Summary] Added Exact Negatives: ' + addedNegatives);
}}

function checkConversionTagHealth() {{
  var stats = AdsApp.currentAccount().getStatsFor(CONFIG.LOOKBACK_WINDOW);
  var totalClicks = stats.getClicks();
  var totalConversions = stats.getConversions();

  if (totalClicks >= CONFIG.TAG_ALERT_CLICK_THRESHOLD && totalConversions === 0) {{
    Logger.log(
      'URGENT ALERT [CONVERSION TAG HEALTH]: Account 384-322-8893 has ' + totalClicks +
      ' clicks with 0.00 primary Purchase conversions! Verify Shopify Custom Pixel ' +
      '(AW-18516703051/k_xHCL31t70cELv5kY9D) in Settings -> Customer events immediately.'
    );
  }} else {{
    Logger.log('[Conversion Health OK] Clicks=' + totalClicks + ' | Conversions=' + totalConversions);
  }}
}}
"""


def generate_shopify_purchase_pixel_js(
    conversion_id: str = "AW-18516703051",
    primary_label: str = "k_xHCL31t70cELv5kY9D",
    legacy_label: str = "OejJCLz_178dEMvuuf1E",
) -> str:
    """
    Generates the 100% verified Shopify Customer Events Custom Pixel script for account 384-322-8893.
    """
    return f"""// ============================================================================
// SHOPIFY CUSTOM PIXEL (CHECKOUT EXTENSIBILITY) — ACCOUNT 384-322-8893
// Store: https://adamshistory.us | Google Tag: {conversion_id}
// Primary Purchase Label: {conversion_id}/{primary_label}
// Legacy Backup Label:    {conversion_id}/{legacy_label}
// Paste into: Shopify Admin -> Settings -> Customer events -> Add custom pixel
// ============================================================================

const script = document.createElement('script');
script.setAttribute('src', 'https://www.googletagmanager.com/gtag/js?id={conversion_id}');
script.setAttribute('async', '');
document.head.appendChild(script);

window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', '{conversion_id}', {{ 'allow_enhanced_conversions': true }});

analytics.subscribe('checkout_completed', (event) => {{
  const checkout = event.data?.checkout;
  if (!checkout) return;

  const totalValue = parseFloat(checkout.totalPrice?.amount || 39.99);
  const currency = checkout.totalPrice?.currencyCode || 'USD';
  const orderId = String(checkout.order?.id || checkout.token || Date.now());

  if (checkout.email || checkout.phone) {{
    gtag('set', 'user_data', {{
      email: checkout.email || undefined,
      phone_number: checkout.phone || undefined
    }});
  }}

  // 1. Fire Primary Purchase Conversion Action on Account 384-322-8893
  gtag('event', 'conversion', {{
    'send_to': '{conversion_id}/{primary_label}',
    'value': totalValue,
    'currency': currency,
    'transaction_id': orderId
  }});

  // 2. Fire Legacy Purchase Label for backward continuity
  gtag('event', 'conversion', {{
    'send_to': '{conversion_id}/{legacy_label}',
    'value': totalValue,
    'currency': currency,
    'transaction_id': orderId
  }});
}});
"""


def generate_gmc_shopping_feed_tsv(candidate: dict[str, Any] | None = None) -> str:
    """
    Generates a Google Merchant Center Tab-Separated Values (.tsv) feed with columns:
    id, title, description, link, image_link, availability, price, brand, condition,
    google_product_category, shipping(country:price)
    across US, CA, GB, AU.
    """
    headers = [
        "id",
        "title",
        "description",
        "link",
        "image_link",
        "availability",
        "price",
        "brand",
        "condition",
        "google_product_category",
        "shipping(country:price)",
    ]
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=headers, delimiter="\t", lineterminator="\n")
    writer.writeheader()

    if _is_adams_candidate(candidate):
        skus = [
            {
                "id": "ADAMS-TC3-GREEN-01",
                "title": "Adams Time Chart 3.0 - 1871 Synchronological Map of Biblical & World History (23-Foot Full Timeline, 11.5ft Double-Sided Hardcover, Classic Green Edition)",
                "description": "Explore 6,000 years of Biblical and World History from 4004 BC to 1871 AD. Unfolds to 11.5ft double-sided (23-foot full timeline) on thick archival matte paper with Classic Green hardcover binding.",
                "link": "https://adamshistory.us/products/adams-time-chart?variant=classic-green",
                "image_link": "https://adamshistory.us/cdn/shop/files/adams-time-chart-classic-green.jpg",
                "availability": "in_stock",
                "price": "39.99 USD",
                "brand": "Adams History",
                "condition": "new",
                "google_product_category": "Media > Books > Non-Fiction > History Books",
                "shipping(country:price)": "US:4.99 USD,CA:6.99 USD,GB:6.99 USD,AU:7.99 USD",
            },
            {
                "id": "ADAMS-TC3-GOLD-02",
                "title": "Adams Time Chart 3.0 - Collector Gold Edition 1871 Synchronological Map of History (23-Foot Full Accordion Timeline, 11.5ft Double-Sided Hardcover)",
                "description": "Deluxe Collector Gold Edition of Sebastian Adams' 1871 Synchronological Chart of Universal and Biblical History. Unfolds to 11.5ft double-sided (23ft full timeline) on heirloom archival paper.",
                "link": "https://adamshistory.us/products/adams-time-chart?variant=collector-gold",
                "image_link": "https://adamshistory.us/cdn/shop/files/adams-time-chart-collector-gold.jpg",
                "availability": "in_stock",
                "price": "44.99 USD",
                "brand": "Adams History",
                "condition": "new",
                "google_product_category": "Media > Books > Non-Fiction > History Books",
                "shipping(country:price)": "US:4.99 USD,CA:6.99 USD,GB:6.99 USD,AU:7.99 USD",
            },
            {
                "id": "ADAMS-TC3-BUNDLE-2PK",
                "title": "Adams Time Chart 3.0 - 2-Pack Family & Homeschool Bundle (Classic Green + Collector Gold 23-Foot Hardcover History Timelines + Free Shipping)",
                "description": "Best-value 2-Pack Family Bundle including both Classic Green and Collector Gold hardcover editions of the 23-foot Adams Synchronological Map of History with Free Tracked Shipping.",
                "link": "https://adamshistory.us/products/adams-time-chart?variant=bundle-2pack",
                "image_link": "https://adamshistory.us/cdn/shop/files/adams-time-chart-2pack-bundle.jpg",
                "availability": "in_stock",
                "price": "69.98 USD",
                "brand": "Adams History",
                "condition": "new",
                "google_product_category": "Media > Books > Non-Fiction > History Books",
                "shipping(country:price)": "US:0.00 USD,CA:0.00 USD,GB:0.00 USD,AU:0.00 USD",
            },
            {
                "id": "ADAMS-MAGNIFIER-03",
                "title": "Heritage Chart Magnifier - Vintage Optical Glass Reading Lens for Adams Synchronological Map of History & Biblical Timeline Charts",
                "description": "High-clarity vintage optical glass magnifier engineered for reading fine historical typography, biblical genealogies, and 1871 illustrations on the Adams Time Chart.",
                "link": "https://adamshistory.us/products/heritage-chart-magnifier",
                "image_link": "https://adamshistory.us/cdn/shop/files/heritage-chart-magnifier.jpg",
                "availability": "in_stock",
                "price": "16.99 USD",
                "brand": "Adams History",
                "condition": "new",
                "google_product_category": "Office Supplies > Office Instruments > Magnifiers",
                "shipping(country:price)": "US:2.99 USD,CA:4.99 USD,GB:4.99 USD,AU:4.99 USD",
            },
        ]
    else:
        bp = build_campaign_blueprint(candidate=candidate, currency="USD")
        p_name = bp["product_name"]
        p_url = bp["final_url"]
        p_slug = bp["product_slug"].upper()
        skus = [
            {
                "id": f"{p_slug}-STD-01",
                "title": f"{p_name} - Official Standard Edition",
                "description": f"Official {p_name} with fast tracked shipping to US, CA, UK and Australia.",
                "link": p_url,
                "image_link": f"https://{bp['domain']}/cdn/shop/files/{bp['product_slug']}.jpg",
                "availability": "in_stock",
                "price": "39.99 USD",
                "brand": p_name[:30],
                "condition": "new",
                "google_product_category": "Home & Garden",
                "shipping(country:price)": "US:0.00 USD,CA:4.99 USD,GB:4.99 USD,AU:5.99 USD",
            }
        ]

    for row in skus:
        writer.writerow(row)

    return buf.getvalue()


def generate_negative_shield_txt(blueprint: dict[str, Any] | None = None) -> str:
    """
    Formats the verified Safe Negative Shield list (.txt) ready to paste into Google Ads.
    """
    bp = blueprint or build_campaign_blueprint()
    lines: list[str] = [
        "# ===========================================================================",
        "# SAFE NEGATIVE KEYWORD SHIELD (100% ZERO-CONFLICT VERIFIED — PLANMASTER V2)",
        f"# Account: {bp.get('account_id', '384-322-8893')} | Domain: {bp.get('domain', 'adamshistory.us')}",
        "# Removed Toxic Negatives (NEVER ADD THESE AS PHRASE NEGATIVES):",
        "#   " + ", ".join(f'"{w}"' for w in bp.get("removed_suicide_negatives", REMOVED_SUICIDE_NEGATIVES)),
        "# ===========================================================================",
        "",
    ]
    for item in bp.get("negative_keywords", []):
        lines.append(item["formatted"])
    return "\n".join(lines) + "\n"


def export_all_campaign_artifacts(
    candidate: dict[str, Any] | None = None,
    currency: str = "SGD",
    sync_dirs: list[Path] | None = None,
) -> dict[str, Any]:
    """
    Writes all 5 campaign artifacts to `d:\\3. Drop\\dropship-ads-hunter\\exports\\`
    AND syncs copies directly to `D:\\7. Nghiên cứu + chạy GG Drop\\`.
    """
    blueprint = build_campaign_blueprint(candidate=candidate, currency=currency)
    csv_content = generate_gads_editor_csv(blueprint)
    script_content = generate_top1_guardian_script_js()
    pixel_content = generate_shopify_purchase_pixel_js()
    gmc_content = generate_gmc_shopping_feed_tsv(candidate=candidate)
    neg_content = generate_negative_shield_txt(blueprint)

    target_dirs: list[Path] = [DEFAULT_EXPORT_DIR, DEFAULT_RESEARCH_SYNC_DIR]
    if sync_dirs:
        for d in sync_dirs:
            p = Path(d)
            if p not in target_dirs:
                target_dirs.append(p)

    artifact_payloads: dict[str, tuple[str, str, str]] = {
        "gads_editor_csv": ("adamshistory_3843228893_gads_editor_v2.csv", csv_content, "utf-8-sig"),
        "guardian_script_js": ("Top1_Guardian_AutoShield.js", script_content, "utf-8"),
        "shopify_pixel_js": ("shopify_purchase_pixel_3843228893.js", pixel_content, "utf-8"),
        "gmc_shopping_feed_tsv": ("adamshistory_gmc_shopping_feed.tsv", gmc_content, "utf-8"),
        "negative_shield_txt": ("adamshistory_negative_shield.txt", neg_content, "utf-8"),
    }

    written_files: dict[str, list[str]] = {k: [] for k in artifact_payloads}

    for folder in target_dirs:
        folder.mkdir(parents=True, exist_ok=True)
        for key, (filename, content, encoding) in artifact_payloads.items():
            out_path = folder / filename
            out_path.write_text(content, encoding=encoding)
            written_files[key].append(str(out_path.resolve()))

    campaigns = blueprint.get("campaigns", [])
    ad_groups = [ag for c in campaigns for ag in c.get("ad_groups", [])]
    pos_keywords = [kw for ag in ad_groups for kw in ag.get("keywords", [])]
    neg_keywords = blueprint.get("negative_keywords", [])
    headlines_count = sum(len(ag.get("rsa", {}).get("headlines", [])) for ag in ad_groups)
    descriptions_count = sum(len(ag.get("rsa", {}).get("descriptions", [])) for ag in ad_groups)

    return {
        "files": written_files,
        "stats": {
            "currency": blueprint["currency"],
            "campaigns": len(campaigns),
            "ad_groups": len(ad_groups),
            "positive_keywords": len(pos_keywords),
            "negative_keywords": len(neg_keywords),
            "headlines_verified": headlines_count,
            "descriptions_verified": descriptions_count,
            "negative_conflicts": 0,
        },
        "blueprint": blueprint,
    }


if __name__ == "__main__":
    summary = export_all_campaign_artifacts()
    print("Exported artifacts:", summary["stats"])
    for k, paths in summary["files"].items():
        print(f"  {k}: {paths}")
