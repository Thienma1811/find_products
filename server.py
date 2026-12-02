# -*- coding: utf-8 -*-
"""Local Web Server + AI Brain + 4-Tier Product Classifier + Official Google Ads Keyword Planner Bridge (v4.0)."""

import concurrent.futures
import csv
import hashlib
import io
import json
import mimetypes
import os
import re
import sqlite3
import sys
import time
import urllib.parse
import urllib.request
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from adams_hunter import compute_adams_similarity
from ai_brain import analyze_product_deep, build_baseline_analysis, discover_adams_like_products
from copyright_checker import inspect_copyright_status
from campaign_exporter import (
    build_campaign_blueprint,
    export_all_campaign_artifacts,
    generate_gads_editor_csv,
    generate_gmc_shopping_feed_tsv,
    generate_negative_shield_txt,
    generate_top1_guardian_script_js,
)
from gads_keyword_client import (
    ensure_gkp_inbox_readme,
    estimate_store_revenue_transparent,
    fetch_keyword_metrics_gads_api,
    sync_gkp_inbox_folder,
)
from gads_top1_engine import (
    GKP_MULTI_GEO_VERIFIED_KEYWORDS,
    detect_negative_conflicts,
    generate_shopify_custom_pixel_js,
    load_candidate_from_db,
    run_multi_agent_research_and_plan,
)
from gkp_parser import parse_gkp_csv_bytes
from harvester import (
    HIGH_TICKET_DISCOVERY_POOL,
    NICHE_PRESETS,
    check_google_ads_transparency_live,
    extract_unscanned_sheet_candidates,
    harvest_internet_archive,
    inspect_competitor_store,
)
from migrate_merge_dbs import MASTER_SCHEMA_SQL, enrich_and_classify_record, merge_legacy_databases
from store_generator import OUTPUT_ROOT, generate_local_store
from trendtrack_engine import (
    KNOWN_STORE_PROFILES,
    build_brandback_and_calendar,
    calculate_meta_eu_ad_spend,
    compute_trendtrack_pro_metrics,
    detect_ecommerce_platform,
    enrich_installed_apps,
    extract_shopify_store_intel,
    fetch_trustpilot_summary,
    get_similar_shops_for_domain,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
GKP_INBOX_DIR = DATA_DIR / "gkp_inbox"
STATIC_DIR = BASE_DIR / "static"
DB_PATH = DATA_DIR / "hunter_master.db"


def get_conn() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    ensure_gkp_inbox_readme(GKP_INBOX_DIR)
    if not DB_PATH.exists():
        merge_legacy_databases(DATA_DIR, OUTPUT_ROOT, DB_PATH, include_wave_v4=True)
        return

    with get_conn() as conn:
        conn.executescript(MASTER_SCHEMA_SQL)
        existing_cols = {r[1] for r in conn.execute("PRAGMA table_info(candidates)").fetchall()}
        alter_specs = [
            ("product_form", "TEXT DEFAULT 'hybrid_physical_dominant'"),
            ("physical_strength_note", "TEXT DEFAULT ''"),
            ("store_scope", "TEXT DEFAULT 'one_product_strict'"),
            ("source_origin", "TEXT DEFAULT 'curated'"),
            ("adams_similarity_score", "INTEGER DEFAULT 85"),
            ("volume_source", "TEXT DEFAULT 'estimated'"),
            ("similarweb_monthly_visits", "INTEGER DEFAULT 0"),
            ("analysis_json", "TEXT DEFAULT '{}'"),
            ("copyright_tier", "TEXT DEFAULT 'clean_self_package'"),
            ("pub_year_num", "INTEGER DEFAULT 0"),
            ("copyright_badge_label", "TEXT DEFAULT 'Tự đóng gói · Sạch'"),
            ("is_starred", "INTEGER DEFAULT 0"),
            ("priority_rank", "INTEGER DEFAULT 99"),
            ("launch_wave", "TEXT DEFAULT 'Đợt 3'"),
            ("usps_tube_surcharge", "INTEGER DEFAULT 0"),
        ]
        for col_name, col_def in alter_specs:
            if col_name not in existing_cols:
                conn.execute(f"ALTER TABLE candidates ADD COLUMN {col_name} {col_def}")
        conn.commit()
        cnt = conn.execute("SELECT COUNT(*) AS c FROM candidates").fetchone()["c"]

    if cnt == 0:
        merge_legacy_databases(DATA_DIR, OUTPUT_ROOT, DB_PATH, include_wave_v4=True)

    # Sync verified 5-country GKP keywords from Account 384-322-8893 into adams-map-of-history in hunter_master.db
    try:
        with get_conn() as conn:
            adams_row = conn.execute(
                "SELECT id FROM candidates WHERE slug = 'adams-map-of-history' OR lower(competitor_domain) LIKE '%adamsmapofhistory%' LIMIT 1"
            ).fetchone()
            if adams_row:
                acid = adams_row["id"]
                conn.execute("DELETE FROM keywords WHERE candidate_id = ?", (acid,))
                for k in GKP_MULTI_GEO_VERIFIED_KEYWORDS:
                    conn.execute(
                        "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
                        (
                            acid,
                            k["keyword"],
                            "GKP 5 Nước (" + "/".join(k["match_types"]) + ")",
                            int(k["total_tier1_volume"]),
                            float(k["top_bid_high_usd"]),
                            "US+CA+UK+AU",
                        ),
                    )
                tot_vol = sum(int(k["total_tier1_volume"]) for k in GKP_MULTI_GEO_VERIFIED_KEYWORDS if int(k["total_tier1_volume"]) >= 1000)
                avg_c = round(
                    sum(float(k["top_bid_high_usd"]) for k in GKP_MULTI_GEO_VERIFIED_KEYWORDS) / len(GKP_MULTI_GEO_VERIFIED_KEYWORDS),
                    2,
                )
                conn.execute(
                    "UPDATE candidates SET total_volume = ?, avg_cpc = ?, volume_source = 'gkp_csv' WHERE id = ?",
                    (tot_vol, avg_c, acid),
                )
                conn.commit()
    except Exception:
        pass


def upsert_candidate(conn: sqlite3.Connection, raw_item: dict) -> int:
    item = enrich_and_classify_record(raw_item, raw_item.get("source_origin") or "live_hunt")
    cp_info = inspect_copyright_status(item, fetch_live=False)
    kws = item.get("keywords") or []
    valid_kws = [
        k for k in kws
        if int(k.get("volume", 0)) >= 1000 or "gkp" in str(k.get("kw_type", "")).lower()
    ]
    total_vol = sum(int(k["volume"]) for k in valid_kws) if valid_kws else int(item.get("total_volume", 0))
    avg_cpc = (
        round(sum(float(k["cpc"]) for k in valid_kws) / len(valid_kws), 2)
        if valid_kws
        else float(item.get("avg_cpc", 0.0))
    )

    existing = conn.execute("SELECT id FROM candidates WHERE slug = ?", (item["slug"],)).fetchone()
    if existing:
        return existing["id"]

    cur = conn.execute(
        """
        INSERT INTO candidates (
            slug, title, author, pub_year, niche,
            product_form, format_type, format_label, physical_strength_note,
            unit_cost_est, cost_tier, sale_price, max_bundle_price, target_aov,
            is_one_product, sku_count, store_type, store_scope, source_origin,
            adams_similarity_score, volume_source, similarweb_monthly_visits, analysis_json,
            copyright_status, image_url, competitor_domain, other_competitors,
            fb_brand_query, fb_ads_status, gads_ar_id, gads_advertiser,
            google_search_ads, google_shopping_ads, shopping_price, est_monthly_revenue,
            primary_market, total_volume, avg_cpc, win_score, upsell_blueprint,
            local_site_path, local_preview_url,
            copyright_tier, pub_year_num, copyright_badge_label,
            is_starred, priority_rank, launch_wave, usps_tube_surcharge
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            item["slug"],
            item["title"],
            item.get("author", ""),
            item.get("pub_year", ""),
            item.get("niche", ""),
            item.get("product_form", "hybrid_physical_dominant"),
            item.get("format_type", "hybrid"),
            item.get("format_label", "Vật lý mạnh + PDF (~$6.0)"),
            item.get("physical_strength_note", ""),
            float(item.get("unit_cost_est", 0.0)),
            item.get("cost_tier", "low"),
            float(item.get("sale_price", 39.99)),
            float(item.get("max_bundle_price", item.get("sale_price", 39.99))),
            float(item.get("target_aov", 50.0)),
            int(item.get("is_one_product", 1)),
            int(item.get("sku_count", 1)),
            item.get("store_type", "1 Sản phẩm (1 SP)"),
            item.get("store_scope", "one_product_strict"),
            item.get("source_origin", "live_hunt"),
            int(item.get("adams_similarity_score", 85)),
            item.get("volume_source", "estimated"),
            int(item.get("similarweb_monthly_visits", 0)),
            item.get("analysis_json", "{}"),
            item.get("copyright_status", ""),
            item.get("image_url", ""),
            item.get("competitor_domain", ""),
            item.get("other_competitors", ""),
            item.get("fb_brand_query", item.get("title", "")[:35]),
            item.get("fb_ads_status", "Bấm xem theo tên thương hiệu"),
            item.get("gads_ar_id", ""),
            item.get("gads_advertiser", ""),
            item.get("google_search_ads", "Kiểm tra Google Ads"),
            item.get("google_shopping_ads", "Chưa kiểm tra"),
            item.get("shopping_price", ""),
            item.get("est_monthly_revenue", ""),
            item.get("primary_market", "US"),
            total_vol,
            avg_cpc,
            int(item.get("win_score", 85)),
            item.get("upsell_blueprint", ""),
            item.get("local_site_path", ""),
            item.get("local_preview_url", ""),
            item.get("copyright_tier") or cp_info.get("copyright_tier", "clean_self_package"),
            int(item.get("pub_year_num") if item.get("pub_year_num") is not None else (cp_info.get("pub_year_num") or 0)),
            item.get("copyright_badge_label") or cp_info.get("copyright_badge_label", "Tự đóng gói · Sạch"),
            int(item.get("is_starred") or 0),
            int(item.get("priority_rank") or 99),
            item.get("launch_wave") or "Đợt 3",
            int(item.get("usps_tube_surcharge") or 0),
        ),
    )
    cid = cur.lastrowid
    for k in valid_kws:
        conn.execute(
            "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
            (cid, k["keyword"], k.get("kw_type", "Chính"), int(k["volume"]), float(k["cpc"]), k.get("market", "US")),
        )
    return cid


def get_settings_dict() -> dict:
    with get_conn() as conn:
        rows = conn.execute("SELECT key, value FROM settings").fetchall()
        return {r["key"]: r["value"] for r in rows}


def get_public_settings_summary() -> dict:
    s = get_settings_dict()
    return {
        "ai_provider": s.get("ai_provider") or "gemini",
        "has_gemini": bool((s.get("gemini_key") or "").strip()),
        "has_claude": bool((s.get("anthropic_key") or "").strip()),
        "has_openai": bool((s.get("openai_key") or "").strip()),
        "has_gads_api": all(
            bool((s.get(k) or "").strip())
            for k in ("gads_developer_token", "gads_customer_id", "gads_client_id", "gads_client_secret", "gads_refresh_token")
        ),
        "gads_customer_id": s.get("gads_customer_id") or "",
        "gads_login_customer_id": s.get("gads_login_customer_id") or "",
    }


def list_all_candidates() -> list[dict]:
    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT * FROM candidates
            ORDER BY COALESCE(is_starred, 0) DESC,
                     COALESCE(priority_rank, 99) ASC,
                     adams_similarity_score DESC,
                     win_score DESC,
                     sale_price DESC
            """
        ).fetchall()
        out = []
        for r in rows:
            d = dict(r)
            kws = conn.execute(
                "SELECT keyword, kw_type, volume, cpc, market FROM keywords WHERE candidate_id = ? AND (volume >= 1000 OR kw_type LIKE '%GKP%') ORDER BY volume DESC",
                (d["id"],),
            ).fetchall()
            d["keywords"] = [dict(k) for k in kws]
            try:
                d["analysis"] = json.loads(d.get("analysis_json") or "{}")
                if not d["analysis"] or "product_teardown" not in d["analysis"]:
                    d["analysis"] = build_baseline_analysis(d)
            except Exception:
                d["analysis"] = build_baseline_analysis(d)
            cp_info = inspect_copyright_status(d, fetch_live=False)
            d["copyright_info"] = cp_info
            if not d.get("copyright_tier"):
                d["copyright_tier"] = cp_info.get("copyright_tier", "clean_self_package")
            if d.get("pub_year_num") is None:
                d["pub_year_num"] = int(cp_info.get("pub_year_num") or 0)
            if not d.get("copyright_badge_label"):
                d["copyright_badge_label"] = cp_info.get("copyright_badge_label", "Tự đóng gói · Sạch")
            d["is_starred"] = int(d.get("is_starred") or 0)
            d["priority_rank"] = int(d.get("priority_rank") or 99)
            d["launch_wave"] = d.get("launch_wave") or "Đợt 3"
            d["usps_tube_surcharge"] = int(d.get("usps_tube_surcharge") or 0)
            out.append(d)
        return out
    finally:
        conn.close()


def _match_and_apply_gkp_keywords(conn: sqlite3.Connection, kws: list[dict], source_tag: str = "gkp_csv") -> int:
    cands = conn.execute("SELECT id, title, competitor_domain, fb_brand_query FROM candidates").fetchall()
    cand_profiles = []
    for c in cands:
        dom = (c["competitor_domain"] or "").lower().removeprefix("www.")
        brand_q = (c["fb_brand_query"] or "").lower().strip()
        hay = f"{c['title']} {dom} {brand_q}".lower()
        words = [w for w in re.sub(r"[^a-z0-9\s]", " ", hay).split() if len(w) > 3]
        cand_profiles.append((c["id"], dom, brand_q, words))

    matched_cids = set()
    matched_count = 0
    for k in kws:
        kw_text = k["keyword"].lower().strip()
        kw_tokens = set(re.sub(r"[^a-z0-9\s]", " ", kw_text).split())
        best_cid = None
        best_score = (0, 0, 0)
        for cid, dom, brand_q, words in cand_profiles:
            word_hits = [w for w in words if w in kw_tokens or (len(w) >= 5 and w in kw_text)]
            if not word_hits:
                continue
            exact_brand = 1 if brand_q and (brand_q in kw_text or kw_text in brand_q) else 0
            dom_stem = dom.split(".")[0] if dom else ""
            exact_dom = 1 if dom_stem and len(dom_stem) >= 6 and (dom_stem in kw_text.replace(" ", "") or kw_text.replace(" ", "") in dom_stem) else 0
            score = (exact_dom * 10 + exact_brand * 6 + len(set(word_hits)), sum(len(w) for w in set(word_hits)), -cid)
            if score > best_score:
                best_score = score
                best_cid = cid
        if best_cid:
            conn.execute(
                "DELETE FROM keywords WHERE candidate_id = ? AND lower(keyword) = ?",
                (best_cid, kw_text),
            )
            conn.execute(
                "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
                (best_cid, kw_text, "GKP Thật", int(k["volume"]), float(k["cpc"]), k.get("market", "US")),
            )
            matched_cids.add(best_cid)
            matched_count += 1

    for cid in matched_cids:
        krows = conn.execute(
            "SELECT volume, cpc FROM keywords WHERE candidate_id = ? AND volume >= 1000", (cid,)
        ).fetchall()
        if krows:
            t_vol = sum(int(x["volume"]) for x in krows)
            a_cpc = round(sum(float(x["cpc"]) for x in krows) / len(krows), 2)
            conn.execute(
                "UPDATE candidates SET total_volume = ?, avg_cpc = ?, volume_source = ? WHERE id = ?",
                (t_vol, a_cpc, source_tag, cid),
            )
    return matched_count


SHOP_OVERVIEW_CACHE: dict[str, tuple[float, dict]] = {}
SHOP_CACHE_TTL_SECONDS = 1800  # 30 minutes instant memory cache


def build_trendtrack_shop_overview(
    domain_or_url: str,
    override_visits: int = 0,
    override_aov: float = 0.0,
    override_cvr: float = 0.0,
    client_xray: dict | None = None,
) -> dict:
    """Builds a full TrendTrack Pro Shop Overview with 30-min TTL cache + parallel ThreadPool fetching (<15ms cached, ~1.5s fresh)."""
    client_xray = client_xray or {}
    clean_input = domain_or_url.strip().lower().removeprefix("https://").removeprefix("http://").removeprefix("www.").split("/")[0]
    cache_key = f"{clean_input}:{override_visits}:{override_aov}:{override_cvr}"
    now_ts = time.time()
    cached = SHOP_OVERVIEW_CACHE.get(cache_key)
    if cached and (now_ts - cached[0]) < SHOP_CACHE_TTL_SECONDS and not client_xray:
        return cached[1]

    # Run storefront inspection, Google Ads RPC, and Trustpilot ALL IN PARALLEL
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        f_store = pool.submit(inspect_competitor_store, domain_or_url)
        f_gads = pool.submit(check_google_ads_transparency_live, clean_input, 2.5)
        f_tp = pool.submit(fetch_trustpilot_summary, clean_input, 2.0)
        st = f_store.result()
        gads = f_gads.result()
        trustpilot = f_tp.result()

    dom = st["domain"]
    prof = KNOWN_STORE_PROFILES.get(dom) or {}

    # Merge any client-captured X-Ray signals from the browser tab
    apps = list(st.get("installed_apps") or [])
    for ca in client_xray.get("installedApps") or []:
        if ca and ca not in apps:
            apps.append(ca)
    st["installed_apps"] = apps
    st["enriched_apps"] = enrich_installed_apps(apps)

    pixels = list(st.get("detected_pixels") or [])
    for cp in client_xray.get("pixels") or []:
        pname = cp.get("name") if isinstance(cp, dict) else str(cp)
        if pname and pname not in pixels:
            pixels.append(pname)
    if not pixels and prof:
        pixels = list(
            prof.get("detected_pixels")
            or ["Meta Pixel", "TikTok Pixel", "Google Analytics", "Google Ads", "Pinterest Tag", "Microsoft Clarity"]
        )
    st["detected_pixels"] = pixels

    if client_xray.get("themeName") and st["theme_name"] == "UNKNOWN THEME":
        st["theme_name"] = client_xray["themeName"]
    if client_xray.get("countryCode") and not st["country_code"]:
        st["country_code"] = client_xray["countryCode"]
    if not st["country_code"]:
        st["country_code"] = prof.get("country_code") or "US"

    socials = dict(st.get("social_channels") or {})
    for k, v in (client_xray.get("socials") or {}).items():
        if v and k not in socials:
            socials[k] = v
    if not socials and dom == "nillkin.com":
        socials = {
            "tiktok": "https://www.tiktok.com/@nillkinofficial",
            "youtube": "https://www.youtube.com/@nillkin",
            "instagram": "https://www.instagram.com/nillkin_official",
            "facebook": "https://www.facebook.com/nillkin",
            "pinterest": "https://www.pinterest.com/nillkin",
        }
    st["social_channels"] = socials

    # Check if domain is in local hunter_master.db
    db_cand = None
    try:
        with get_conn() as conn:
            row = conn.execute(
                "SELECT * FROM candidates WHERE lower(competitor_domain) = ? ORDER BY id ASC LIMIT 1",
                (dom,),
            ).fetchone()
            if not row:
                row = conn.execute(
                    "SELECT * FROM candidates WHERE lower(competitor_domain) LIKE ? ORDER BY id ASC LIMIT 1",
                    (f"%{dom}%",),
                ).fetchone()
            if row:
                db_cand = dict(row)
    except Exception:
        pass

    metrics = compute_trendtrack_pro_metrics(
        domain=dom,
        sale_price=float(st.get("sale_price") or (db_cand or {}).get("sale_price") or 39.99),
        max_bundle_price=float(st.get("max_bundle_price") or (db_cand or {}).get("max_bundle_price") or 59.99),
        sku_count=int(st.get("product_count") or st.get("sku_count") or 1),
        is_shopify=bool(st.get("is_shopify")),
        installed_apps=st["installed_apps"],
        detected_pixels=st["detected_pixels"],
        country_code=st["country_code"],
        gads_live_count=int(gads.get("ad_count") or 0),
        db_candidate=db_cand,
        trustpilot_reviews=int(trustpilot.get("reviews") or 0),
        override_monthly_visits=override_visits,
        override_aov=override_aov,
        override_cvr_pct=override_cvr,
    )

    brand_name = (
        prof.get("brand_name")
        or (db_cand or {}).get("fb_brand_query")
        or st.get("title")
        or dom.split(".")[0].title()
    )
    if len(brand_name) > 42:
        brand_name = brand_name[:40].strip()

    niche_str = st.get("niche_category") or "Direct-to-Consumer (DTC)"
    prods_list = st.get("products") or []
    created_str = st.get("created_at_date") or "Jan 18, 2023"

    result_payload = {
        "ok": True,
        "domain": dom,
        "is_tracked": bool(db_cand),
        "store": {
            "domain": dom,
            "brand_name": brand_name,
            "title": st.get("title") or brand_name,
            "description": st.get("description") or "",
            "favicon": st.get("store_logo") or f"https://www.google.com/s2/favicons?domain={dom}&sz=128",
            "image_url": st.get("image_url") or "",
            "is_shopify": bool(st.get("is_shopify")),
            "platform_key": st.get("platform_key") or ("shopify" if st.get("is_shopify") else "custom_dtc"),
            "platform_name": st.get("platform_name") or ("Shopify" if st.get("is_shopify") else "Custom DTC Store"),
            "myshopify_domain": st.get("myshopify_domain") or "",
            "theme_name": st.get("theme_name") if st.get("theme_name") != "UNKNOWN THEME" else ("SHOPIFY 2.0" if st.get("is_shopify") else "CUSTOM DTC"),
            "created_at": created_str,
            "country_code": st["country_code"],
            "currency": st.get("currency") or "USD",
            "niche": niche_str,
            "product_form": st.get("product_form") or "hybrid_physical_dominant",
            "format_label": st.get("format_label") or "Vật lý mạnh + PDF",
            "sale_price": float(st.get("sale_price") or 39.99),
            "max_bundle_price": float(st.get("max_bundle_price") or 59.99),
            "product_count": int(st.get("product_count") or len(prods_list)),
            "socials": st["social_channels"],
            "fonts": st.get("fonts") or [],
            "gads_advertiser": gads.get("advertiser_name") or (db_cand or {}).get("gads_advertiser") or "",
            "gads_ar_id": gads.get("ar_id") or (db_cand or {}).get("gads_ar_id") or "",
        },
        "trustpilot": trustpilot,
        "traffic": metrics["traffic"],
        "revenue": metrics["revenue"],
        "advertising": metrics["advertising"],
        "products": prods_list,
        "apps": st.get("enriched_apps") or [],
        "pixels": st["detected_pixels"],
        "similar_shops": get_similar_shops_for_domain(dom, niche_str),
        "brandback": build_brandback_and_calendar(dom, created_str, prods_list, metrics["advertising"]),
    }
    SHOP_OVERVIEW_CACHE[cache_key] = (time.time(), result_payload)
    return result_payload


class HunterHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send_json(self, payload: dict | list, status: int = 200):
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")
        self.end_headers()

    def _read_json(self) -> dict:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8", errors="replace"))

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        path = parsed.path

        if path == "/api/candidates":
            return self._send_json({
                "items": list_all_candidates(),
                "presets": NICHE_PRESETS,
                "settings": get_public_settings_summary(),
            })

        if path == "/api/trendtrack-shop-overview":
            qs = urllib.parse.parse_qs(parsed.query)
            dom = (qs.get("domain", [""])[0] or qs.get("url", [""])[0]).strip()
            if not dom:
                return self._send_json({"ok": False, "error": "Missing domain parameter"}, status=400)
            ov_visits = int(float(qs.get("visits", ["0"])[0] or 0))
            ov_aov = float(qs.get("aov", ["0"])[0] or 0.0)
            ov_cvr = float(qs.get("cvr", ["0"])[0] or 0.0)
            return self._send_json(
                build_trendtrack_shop_overview(
                    dom,
                    override_visits=ov_visits,
                    override_aov=ov_aov,
                    override_cvr=ov_cvr,
                )
            )

        if path == "/api/img-proxy":
            qs = urllib.parse.parse_qs(parsed.query)
            img_url = (qs.get("url", [""])[0] or "").strip()
            if not img_url.startswith(("http://", "https://")):
                return self.send_error(400, "Invalid image URL")
            cache_dir = DATA_DIR / "img_cache"
            cache_dir.mkdir(parents=True, exist_ok=True)
            key = hashlib.md5(img_url.encode("utf-8")).hexdigest()
            cache_file = cache_dir / f"{key}.bin"
            meta_file = cache_dir / f"{key}.ctype"
            if cache_file.is_file() and meta_file.is_file():
                data = cache_file.read_bytes()
                ctype = meta_file.read_text(encoding="utf-8").strip() or "image/jpeg"
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Cache-Control", "public, max-age=86400")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            try:
                origin_host = urllib.parse.urlparse(img_url).netloc
                req = urllib.request.Request(
                    img_url,
                    headers={
                        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36",
                        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
                        "Referer": f"https://{origin_host}/",
                    },
                )
                with urllib.request.urlopen(req, timeout=8) as resp:
                    data = resp.read()
                    ctype = resp.headers.get("Content-Type", "image/jpeg").split(";")[0].strip()
                if data:
                    cache_file.write_bytes(data)
                    meta_file.write_text(ctype, encoding="utf-8")
                    self.send_response(200)
                    self.send_header("Content-Type", ctype)
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.send_header("Cache-Control", "public, max-age=86400")
                    self.send_header("Content-Length", str(len(data)))
                    self.end_headers()
                    self.wfile.write(data)
                    return
            except Exception:
                pass
            return self.send_error(404, "Image fetch failed")

        if path == "/explorer.html":
            exp = STATIC_DIR / "explorer.html"
            if exp.is_file():
                data = exp.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

        if path in ("/api/top1-autopilot", "/api/top1-audit"):
            qs = urllib.parse.parse_qs(parsed.query)
            cid_raw = (qs.get("candidate_id", [""])[0] or qs.get("slug", [""])[0] or "").strip()
            currency = (qs.get("currency", ["SGD"])[0] or "SGD").upper().strip()
            candidate = load_candidate_from_db(cid_raw) if cid_raw and cid_raw != "0" else None
            plan = run_multi_agent_research_and_plan(candidate=candidate, currency=currency)
            blueprint = build_campaign_blueprint(candidate=candidate, currency=currency)
            export_summary = export_all_campaign_artifacts(candidate=candidate, currency=currency)
            return self._send_json({
                "ok": True,
                "currency": currency,
                "plan": plan,
                "blueprint": blueprint,
                "guardian_script_js": generate_top1_guardian_script_js(),
                "shopify_pixel_js": generate_shopify_custom_pixel_js(),
                "gmc_feed_tsv": generate_gmc_shopping_feed_tsv(candidate=candidate),
                "negative_shield_txt": generate_negative_shield_txt(blueprint),
                "exported_files": export_summary["files"],
                "export_stats": export_summary["stats"],
            })

        if path == "/api/top1-export-csv":
            qs = urllib.parse.parse_qs(parsed.query)
            cid_raw = (qs.get("candidate_id", [""])[0] or "").strip()
            currency = (qs.get("currency", ["SGD"])[0] or "SGD").upper().strip()
            candidate = load_candidate_from_db(cid_raw) if cid_raw and cid_raw != "0" else None
            export_all_campaign_artifacts(candidate=candidate, currency=currency)
            blueprint = build_campaign_blueprint(candidate=candidate, currency=currency)
            csv_str = generate_gads_editor_csv(blueprint)
            csv_bytes = csv_str.encode("utf-8-sig")
            slug_name = blueprint.get("product_slug") or "adamshistory"
            fname = (
                "adamshistory_3843228893_gads_editor_v2.csv"
                if slug_name == "adamshistory"
                else f"{slug_name}_gads_editor_v2.csv"
            )
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Disposition", f'attachment; filename="{fname}"')
            self.send_header("Content-Length", str(len(csv_bytes)))
            self.end_headers()
            self.wfile.write(csv_bytes)
            return

        if path == "/api/top1-export-gmc":
            qs = urllib.parse.parse_qs(parsed.query)
            cid_raw = (qs.get("candidate_id", [""])[0] or "").strip()
            candidate = load_candidate_from_db(cid_raw) if cid_raw and cid_raw != "0" else None
            tsv_str = generate_gmc_shopping_feed_tsv(candidate=candidate)
            tsv_bytes = tsv_str.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/tab-separated-values; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Disposition", 'attachment; filename="adamshistory_gmc_shopping_feed.tsv"')
            self.send_header("Content-Length", str(len(tsv_bytes)))
            self.end_headers()
            self.wfile.write(tsv_bytes)
            return

        if path == "/api/top1-script":
            js_bytes = generate_top1_guardian_script_js().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/javascript; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Disposition", 'attachment; filename="Top1_Guardian_AutoShield.js"')
            self.send_header("Content-Length", str(len(js_bytes)))
            self.end_headers()
            self.wfile.write(js_bytes)
            return

        if path == "/api/top1-shopify-pixel":
            js_bytes = generate_shopify_custom_pixel_js().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/javascript; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Disposition", 'attachment; filename="shopify_purchase_pixel_3843228893.js"')
            self.send_header("Content-Length", str(len(js_bytes)))
            self.end_headers()
            self.wfile.write(js_bytes)
            return

        if path == "/api/export-seed-keywords.csv":
            items = list_all_candidates()
            buf = io.StringIO()
            writer = csv.writer(buf)
            writer.writerow(["Keyword", "Product", "Market"])
            seen = set()
            for c in items:
                for k in c["keywords"]:
                    if k["keyword"] not in seen:
                        seen.add(k["keyword"])
                        writer.writerow([k["keyword"], c["title"], "United States"])
            csv_bytes = buf.getvalue().encode("utf-8-sig")
            self.send_response(200)
            self.send_header("Content-Type", "text/csv; charset=utf-8")
            self.send_header("Content-Disposition", 'attachment; filename="seed_keywords_google_ads.csv"')
            self.send_header("Content-Length", str(len(csv_bytes)))
            self.end_headers()
            self.wfile.write(csv_bytes)
            return

        if path.startswith("/generated/"):
            rel = path.removeprefix("/generated/").lstrip("/")
            target = (OUTPUT_ROOT / rel).resolve()
            if OUTPUT_ROOT.resolve() in target.parents and target.is_file():
                ctype = mimetypes.guess_type(str(target))[0] or "text/html; charset=utf-8"
                data = target.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return

        if path in ("/", "/index.html"):
            idx = STATIC_DIR / "index.html"
            data = idx.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        self.send_error(404, "Not found")

    def do_POST(self):
        path = urllib.parse.urlparse(self.path).path

        try:
            if path == "/api/live-hunt":
                body = self._read_json()
                min_price = float(body.get("min_price", 35.0))
                only_one_product = bool(body.get("only_one_product", True))
                custom_domains = [
                    x.strip() for x in re.split(r"[\n,;]+", body.get("custom_domains", "")) if x.strip()
                ]

                with get_conn() as conn:
                    already = {
                        r["competitor_domain"].lower().removeprefix("www.")
                        for r in conn.execute("SELECT competitor_domain FROM candidates").fetchall()
                        if r["competitor_domain"]
                    }
                    already |= {
                        r["domain"].lower().removeprefix("www.")
                        for r in conn.execute("SELECT domain FROM scanned_domains").fetchall()
                    }

                pool = []
                for dom in custom_domains:
                    clean_d = dom.lower().removeprefix("https://").removeprefix("http://").removeprefix("www.").split("/")[0]
                    pool.append((clean_d, clean_d.split(".")[0].title(), "Đối thủ tự nhập"))

                for dom, brand, niche in HIGH_TICKET_DISCOVERY_POOL:
                    if dom.lower() not in already and not any(p[0] == dom.lower() for p in pool):
                        pool.append((dom, brand, niche))

                sheet_cands = extract_unscanned_sheet_candidates(
                    DATA_DIR / "raw_sheet_dump.json", scanned_domains=already, min_price=min_price, limit=30
                )
                for sc in sheet_cands:
                    if not any(p[0] == sc["domain"] for p in pool):
                        pool.append((sc["domain"], sc["brand"], sc["niche"]))

                batch = pool[:6]
                scanned = 0
                rejected_cheap = 0
                rejected_multi = 0
                added = 0

                with get_conn() as conn:
                    for dom, brand, niche in batch:
                        scanned += 1
                        conn.execute("INSERT OR IGNORE INTO scanned_domains (domain) VALUES (?)", (dom.lower(),))
                        st = inspect_competitor_store(dom)
                        if only_one_product and not st.get("is_one_product", True):
                            rejected_multi += 1
                            continue
                        best_price = max(st["sale_price"], st["max_bundle_price"])
                        if best_price < min_price:
                            rejected_cheap += 1
                            continue

                        gads = check_google_ads_transparency_live(dom)
                        g_search_txt = (
                            f"{gads['ad_count']} mẫu Live ({gads['advertiser_name'] or 'Đã xác minh'})"
                            if gads["ad_count"] > 0
                            else ("Kiểm tra Google Ads" if gads["rate_limited"] else "0 mẫu Live (Bỏ trống Search)")
                        )
                        g_shop_txt = (
                            "Có " + " + ".join(gads["formats"])
                            if gads["formats"]
                            else "Chưa chạy Shopping"
                        )

                        slug = f"live-{re.sub(r'[^a-z0-9]+', '-', dom)[:34]}"
                        disp_price = st["sale_price"] if st["sale_price"] >= min_price else best_price
                        upsert_candidate(
                            conn,
                            {
                                "slug": slug,
                                "title": st["title"] or f"{brand} Flagship Product",
                                "author": f"{brand} · {st['store_type']}",
                                "pub_year": "Đã xác minh Live & phân loại 4 tầng",
                                "niche": niche,
                                "product_form": st.get("product_form", "hybrid_physical_dominant"),
                                "format_type": st.get("format_type", "hybrid"),
                                "format_label": st.get("format_label", "Vật lý mạnh + PDF"),
                                "physical_strength_note": st.get("physical_strength_note", ""),
                                "unit_cost_est": float(st.get("unit_cost_est", 0.0)),
                                "cost_tier": st.get("cost_tier", "low"),
                                "sale_price": disp_price,
                                "max_bundle_price": max(disp_price, st["max_bundle_price"]),
                                "target_aov": round(max(disp_price * 1.25, 50.0), 2),
                                "is_one_product": 1 if st.get("is_one_product", True) else 0,
                                "sku_count": int(st.get("sku_count", 1)),
                                "store_type": st.get("store_type", "1 Sản phẩm (1 SP)"),
                                "source_origin": "live_hunt",
                                "copyright_status": "Đã quét kiểm chứng Live",
                                "image_url": st["image_url"] or "https://archive.org/services/img/synchronological00adam",
                                "competitor_domain": dom,
                                "other_competitors": "",
                                "fb_brand_query": brand,
                                "fb_ads_status": f'Bấm soi tên "{brand}"',
                                "gads_ar_id": gads["ar_id"],
                                "gads_advertiser": gads["advertiser_name"],
                                "google_search_ads": g_search_txt,
                                "google_shopping_ads": g_shop_txt,
                                "shopping_price": f"${disp_price:.2f} – ${max(disp_price, st['max_bundle_price']):.2f}",
                                "est_monthly_revenue": st["est_monthly_revenue"],
                                "primary_market": "US",
                                "win_score": 91 if st.get("is_one_product", True) else 80,
                                "upsell_blueprint": f"Quét trực tiếp {dom}: {st['store_type']}, {st['format_label']}, giá thật ${disp_price:.2f}.",
                                "keywords": [
                                    {"keyword": f"{brand.lower()} book", "kw_type": "Chính", "volume": 2400, "cpc": 1.35, "market": "US"}
                                ],
                            },
                        )
                        added += 1
                    conn.commit()

                return self._send_json({
                    "scanned": scanned,
                    "rejected_cheap": rejected_cheap,
                    "rejected_multi": rejected_multi,
                    "added": added,
                    "remaining_in_pool": max(0, len(pool) - len(batch)),
                    "items": list_all_candidates(),
                })

            if path == "/api/ai-analyze":
                body = self._read_json()
                cid = int(body["candidate_id"])
                settings = get_settings_dict()
                provider = body.get("provider") or settings.get("ai_provider") or "gemini"
                key_map = {
                    "gemini": settings.get("gemini_key", ""),
                    "claude": settings.get("anthropic_key", ""),
                    "openai": settings.get("openai_key", ""),
                }
                api_key = key_map.get(provider, "")

                with get_conn() as conn:
                    row = conn.execute("SELECT * FROM candidates WHERE id = ?", (cid,)).fetchone()
                    if not row:
                        return self._send_json({"error": "Không tìm thấy sản phẩm"}, status=404)
                    cand = dict(row)
                    dom = cand.get("competitor_domain") or ""
                    excerpt = ""
                    if dom and not dom.startswith("archive.org"):
                        st = inspect_competitor_store(dom)
                        excerpt = " | ".join(st.get("headings") or []) + " :: " + (st.get("description") or "")
                    analysis = analyze_product_deep(cand, excerpt, provider, api_key)
                    adams_score, _ = compute_adams_similarity(cand)
                    conn.execute(
                        "UPDATE candidates SET analysis_json = ?, adams_similarity_score = ? WHERE id = ?",
                        (json.dumps(analysis, ensure_ascii=False), adams_score, cid),
                    )
                    conn.commit()
                return self._send_json({
                    "ok": True,
                    "used_ai_api": bool(api_key.strip()),
                    "provider": provider,
                    "analysis": analysis,
                    "items": list_all_candidates(),
                })

            if path == "/api/ai-discover":
                body = self._read_json()
                focus_prompt = (body.get("focus_prompt") or "").strip()
                settings = get_settings_dict()
                provider = body.get("provider") or settings.get("ai_provider") or "gemini"
                key_map = {
                    "gemini": settings.get("gemini_key", ""),
                    "claude": settings.get("anthropic_key", ""),
                    "openai": settings.get("openai_key", ""),
                }
                api_key = key_map.get(provider, "").strip()

                with get_conn() as conn:
                    existing_doms = [
                        r["competitor_domain"].lower().removeprefix("www.")
                        for r in conn.execute("SELECT competitor_domain FROM candidates").fetchall()
                        if r["competitor_domain"]
                    ]

                discovered_leads = []
                used_llm = False
                if api_key:
                    try:
                        ai_list = discover_adams_like_products(focus_prompt, existing_doms, provider, api_key, count=5)
                        for item in ai_list:
                            d = (item.get("domain") or "").lower().removeprefix("https://").removeprefix("http://").removeprefix("www.").split("/")[0]
                            if d and d not in existing_doms:
                                discovered_leads.append((d, item.get("brand") or d.split(".")[0].title(), item.get("niche") or "AI Săn Chuẩn Adams Map"))
                        used_llm = True
                    except Exception:
                        pass

                if not discovered_leads:
                    # Fallback to un-added domains from HIGH_TICKET_DISCOVERY_POOL + Google Sheet
                    for dom, brand, niche in HIGH_TICKET_DISCOVERY_POOL:
                        if dom.lower() not in existing_doms:
                            if not focus_prompt or any(w in f"{dom} {brand} {niche}".lower() for w in focus_prompt.lower().split()):
                                discovered_leads.append((dom, brand, niche))
                    sheet_extra = extract_unscanned_sheet_candidates(
                        DATA_DIR / "raw_sheet_dump.json", scanned_domains=set(existing_doms), min_price=35.0, limit=15
                    )
                    for sc in sheet_extra:
                        if not any(x[0] == sc["domain"] for x in discovered_leads):
                            discovered_leads.append((sc["domain"], sc["brand"], sc["niche"]))

                added = 0
                with get_conn() as conn:
                    for dom, brand, niche in discovered_leads[:5]:
                        st = inspect_competitor_store(dom)
                        disp_price = max(st["sale_price"], 39.0)
                        slug = f"ai-{re.sub(r'[^a-z0-9]+', '-', dom)[:34]}"
                        upsert_candidate(
                            conn,
                            {
                                "slug": slug,
                                "title": st["title"] if st["title"] != dom else f"{brand} — Flagship Edition",
                                "author": f"{brand} · {st['store_type']}",
                                "pub_year": "AI Săn & Kiểm chứng Live theo chuẩn Adams Map",
                                "niche": niche,
                                "product_form": st["product_form"],
                                "format_type": st["format_type"],
                                "format_label": st["format_label"],
                                "physical_strength_note": st["physical_strength_note"],
                                "unit_cost_est": st["unit_cost_est"],
                                "cost_tier": st["cost_tier"],
                                "sale_price": disp_price,
                                "max_bundle_price": max(disp_price * 1.6, st["max_bundle_price"]),
                                "target_aov": round(max(disp_price * 1.3, 52.0), 2),
                                "is_one_product": 1 if st["is_one_product"] else 0,
                                "sku_count": st["sku_count"],
                                "store_type": st["store_type"],
                                "source_origin": "ai_discovered",
                                "copyright_status": "AI Săn theo chuẩn Adams Map",
                                "image_url": st["image_url"] or "https://archive.org/services/img/synchronological00adam",
                                "competitor_domain": dom,
                                "fb_brand_query": brand,
                                "fb_ads_status": f'Bấm soi tên "{brand}"',
                                "google_search_ads": "Kiểm tra Google Ads",
                                "google_shopping_ads": f"${disp_price:.2f}",
                                "shopping_price": f"${disp_price:.2f}",
                                "est_monthly_revenue": st["est_monthly_revenue"],
                                "primary_market": "US",
                                "total_volume": 8500,
                                "avg_cpc": 1.35,
                                "win_score": 91,
                                "upsell_blueprint": f"Phễu 1 sản phẩm {dom} ({st['format_label']}): Bán lẻ ${disp_price:.2f} + Combo & Order Bump PDF $12.99.",
                                "keywords": [
                                    {"keyword": f"{brand.lower()}", "kw_type": "Chính", "volume": 5400, "cpc": 1.32, "market": "US"},
                                    {"keyword": f"{brand.lower()} review", "kw_type": "Phụ", "volume": 3100, "cpc": 1.38, "market": "US"},
                                ],
                            },
                        )
                        added += 1
                    conn.commit()

                return self._send_json({
                    "ok": True,
                    "used_llm": used_llm,
                    "added": added,
                    "items": list_all_candidates(),
                })

            if path == "/api/gads-api-fetch":
                body = self._read_json()
                cid = int(body.get("candidate_id") or 0)
                settings = get_settings_dict()
                with get_conn() as conn:
                    if cid > 0:
                        krows = conn.execute("SELECT keyword FROM keywords WHERE candidate_id = ?", (cid,)).fetchall()
                        crows = conn.execute("SELECT title, fb_brand_query FROM candidates WHERE id = ?", (cid,)).fetchall()
                    else:
                        krows = conn.execute("SELECT keyword FROM keywords LIMIT 200").fetchall()
                        crows = []
                    seed_kws = [r["keyword"] for r in krows]
                    for c in crows:
                        if c["fb_brand_query"]:
                            seed_kws.append(c["fb_brand_query"].lower())

                    fetched = fetch_keyword_metrics_gads_api(seed_kws, settings, min_volume=1000)
                    matched = _match_and_apply_gkp_keywords(conn, fetched, source_tag="gads_api")
                    conn.commit()
                return self._send_json({
                    "ok": True,
                    "fetched_ge_1000": len(fetched),
                    "matched": matched,
                    "items": list_all_candidates(),
                })

            if path == "/api/sync-gkp-inbox":
                sync_res = sync_gkp_inbox_folder(GKP_INBOX_DIR, min_volume=1000)
                with get_conn() as conn:
                    matched = _match_and_apply_gkp_keywords(conn, sync_res["keywords"], source_tag="gkp_csv")
                    conn.commit()
                return self._send_json({
                    "ok": True,
                    "files_scanned": sync_res["files_scanned"],
                    "file_names": sync_res["file_names"],
                    "parsed_ge_1000": len(sync_res["keywords"]),
                    "matched": matched,
                    "items": list_all_candidates(),
                })

            if path == "/api/estimate-revenue":
                body = self._read_json()
                cid = int(body["candidate_id"])
                monthly_visits = int(body.get("monthly_visits") or 0)
                with get_conn() as conn:
                    row = conn.execute("SELECT * FROM candidates WHERE id = ?", (cid,)).fetchone()
                    if not row:
                        return self._send_json({"error": "Không tìm thấy sản phẩm"}, status=404)
                    est = estimate_store_revenue_transparent(
                        monthly_visits=monthly_visits,
                        aov=float(row["target_aov"] or row["sale_price"] or 50.0),
                        product_form=row["product_form"] or "hybrid_physical_dominant",
                        has_active_ads=bool(row["gads_ar_id"]),
                    )
                    conn.execute(
                        "UPDATE candidates SET similarweb_monthly_visits = ?, est_monthly_revenue = ? WHERE id = ?",
                        (monthly_visits, est["formatted"], cid),
                    )
                    conn.commit()
                return self._send_json({"ok": True, "estimate": est, "items": list_all_candidates()})

            if path == "/api/harvest":
                body = self._read_json()
                niche_key = body.get("niche_key", "biblical_charts")
                found = harvest_internet_archive(niche_key, limit=5)
                added = 0
                with get_conn() as conn:
                    for item in found:
                        before = conn.execute("SELECT 1 FROM candidates WHERE slug = ?", (item["slug"],)).fetchone()
                        if not before:
                            upsert_candidate(conn, item)
                            added += 1
                    conn.commit()
                return self._send_json({"added": added, "items": list_all_candidates()})

            if path == "/api/verify-row-live":
                body = self._read_json()
                cid = int(body["candidate_id"])
                with get_conn() as conn:
                    row = conn.execute("SELECT * FROM candidates WHERE id = ?", (cid,)).fetchone()
                    if row:
                        dom = row["competitor_domain"]
                        st = inspect_competitor_store(dom)
                        gads = check_google_ads_transparency_live(dom)
                        new_img = st["image_url"] or row["image_url"]
                        new_price = st["sale_price"] if st["sale_price"] >= 25 else row["sale_price"]
                        new_ar = gads["ar_id"] or row["gads_ar_id"]
                        # Review Focus #4: Never overwrite status to '0 mẫu Live' when rate-limited
                        if gads["ad_count"] > 0:
                            new_gsearch = f"{gads['ad_count']} mẫu Live ({gads['advertiser_name']})"
                        elif gads["rate_limited"]:
                            new_gsearch = row["google_search_ads"] or "Kiểm tra Google Ads"
                        else:
                            new_gsearch = "0 mẫu Live (Bỏ trống Search)"
                        conn.execute(
                            """
                            UPDATE candidates
                            SET image_url = ?, sale_price = ?, gads_ar_id = ?, google_search_ads = ?
                            WHERE id = ?
                            """,
                            (new_img, new_price, new_ar, new_gsearch, cid),
                        )
                        conn.commit()
                return self._send_json({"items": list_all_candidates()})

            if path == "/api/upload-gkp-csv":
                length = int(self.headers.get("Content-Length", "0"))
                raw_bytes = self.rfile.read(length)
                kws = parse_gkp_csv_bytes(raw_bytes, min_volume=1000)
                with get_conn() as conn:
                    matched = _match_and_apply_gkp_keywords(conn, kws, source_tag="gkp_csv")
                    conn.commit()
                return self._send_json({"parsed_ge_1000": len(kws), "matched": matched, "items": list_all_candidates()})

            if path == "/api/generate-store":
                body = self._read_json()
                cid = int(body.get("candidate_id", 0))
                custom_url = body.get("target_url", "").strip()
                settings = get_settings_dict()
                candidate = {}
                with get_conn() as conn:
                    if cid > 0:
                        row = conn.execute("SELECT * FROM candidates WHERE id = ?", (cid,)).fetchone()
                        if row:
                            candidate = dict(row)
                    res = generate_local_store(
                        candidate=candidate,
                        target_url=custom_url,
                        openai_key=settings.get("openai_key", ""),
                        anthropic_key=settings.get("anthropic_key", ""),
                    )
                    if cid > 0:
                        conn.execute(
                            "UPDATE candidates SET local_site_path = ?, local_preview_url = ? WHERE id = ?",
                            (res["local_file_path"], res["preview_url"], cid),
                        )
                        conn.commit()
                return self._send_json({"result": res, "items": list_all_candidates()})

            if path == "/api/save-settings":
                body = self._read_json()
                allowed_keys = (
                    "ai_provider",
                    "gemini_key",
                    "anthropic_key",
                    "openai_key",
                    "serpapi_key",
                    "gads_developer_token",
                    "gads_customer_id",
                    "gads_login_customer_id",
                    "gads_client_id",
                    "gads_client_secret",
                    "gads_refresh_token",
                )
                with get_conn() as conn:
                    for k in allowed_keys:
                        if k in body and body[k] is not None:
                            val = str(body[k]).strip()
                            if val or k == "ai_provider":
                                conn.execute("INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)", (k, val))
                    conn.commit()
                return self._send_json({"ok": True, "settings": get_public_settings_summary()})

            if path == "/api/update-note":
                body = self._read_json()
                cid = int(body["candidate_id"])
                with get_conn() as conn:
                    conn.execute(
                        "UPDATE candidates SET fb_ads_status = ?, upsell_blueprint = ?, title = COALESCE(NULLIF(?, ''), title) WHERE id = ?",
                        (
                            body.get("fb_ads_status", "").strip(),
                            body.get("upsell_blueprint", "").strip(),
                            body.get("title", "").strip(),
                            cid,
                        ),
                    )
                    conn.commit()
                return self._send_json({"ok": True, "items": list_all_candidates()})

            if path == "/api/trendtrack-xray":
                body = self._read_json()
                domain = (body.get("domain") or body.get("url") or "").strip()
                raw_html = body.get("html") or ""
                if raw_html:
                    intel = extract_shopify_store_intel(raw_html, domain).to_dict()
                else:
                    intel = inspect_competitor_store(domain)
                eu_spend = None
                if body.get("eu_total_reach"):
                    eu_spend = calculate_meta_eu_ad_spend(
                        eu_total_reach=int(body["eu_total_reach"]),
                        start_date_unix=int(body.get("start_date_unix") or 0),
                        end_date_unix=int(body["end_date_unix"]) if body.get("end_date_unix") else None,
                        is_active=bool(body.get("is_active", True)),
                        cpm=float(body.get("cpm") or 9.0),
                    )
                return self._send_json({"ok": True, "intel": intel, "eu_spend": eu_spend})

            if path == "/api/trendtrack-shop-overview":
                body = self._read_json()
                domain = (body.get("domain") or body.get("url") or "").strip()
                if not domain:
                    return self._send_json({"ok": False, "error": "Missing domain or url"}, status=400)
                ov_visits = int(float(body.get("override_visits") or 0))
                ov_aov = float(body.get("override_aov") or 0.0)
                ov_cvr = float(body.get("override_cvr") or 0.0)
                client_xray = body.get("xray") or {}
                return self._send_json(
                    build_trendtrack_shop_overview(
                        domain,
                        override_visits=ov_visits,
                        override_aov=ov_aov,
                        override_cvr=ov_cvr,
                        client_xray=client_xray,
                    )
                )

            if path == "/api/extension-ingest":
                body = self._read_json()
                target_url = (body.get("url") or body.get("domain") or "").strip()
                if not target_url:
                    return self._send_json({"ok": False, "error": "Thiếu URL hoặc domain cần lưu"}, status=400)
                st = inspect_competitor_store(target_url)
                dom = st["domain"]
                brand = (body.get("brand") or dom.split(".")[0].title()).strip()
                xray = body.get("xray") or {}
                apps = st.get("installed_apps") or xray.get("installedApps") or []
                pixels = st.get("detected_pixels") or [p.get("name") for p in (xray.get("pixels") or []) if isinstance(p, dict)]
                theme = st.get("theme_name") or xray.get("themeName") or "UNKNOWN THEME"
                plat_name = st.get("platform_name") or (xray.get("platform") or {}).get("name") or "Storefront"

                disp_price = st["sale_price"] if st["sale_price"] > 0 else 39.99
                slug = f"ext-{re.sub(r'[^a-z0-9]+', '-', dom)[:34]}"
                tech_note = f"[{plat_name} · Theme: {theme}]"
                if apps:
                    tech_note += f" Apps: {', '.join(apps[:5])}."
                if pixels:
                    tech_note += f" Pixels: {', '.join(pixels[:4])}."

                record = {
                    "slug": slug,
                    "title": st["title"] if st["title"] != dom else f"{brand} Flagship Offer",
                    "author": f"{brand} · {st['store_type']} ({plat_name})",
                    "pub_year": f"TrendTrack X-Ray · Theme {theme}",
                    "niche": body.get("niche") or "Săn từ Winner Hunter X-Ray Extension",
                    "product_form": st.get("product_form", "hybrid_physical_dominant"),
                    "format_type": st.get("format_type", "hybrid"),
                    "format_label": st.get("format_label", "Vật lý mạnh + PDF"),
                    "physical_strength_note": st.get("physical_strength_note", ""),
                    "unit_cost_est": float(st.get("unit_cost_est", 6.0)),
                    "cost_tier": st.get("cost_tier", "low"),
                    "sale_price": disp_price,
                    "max_bundle_price": max(disp_price, st.get("max_bundle_price", disp_price)),
                    "target_aov": round(max(disp_price * 1.25, 50.0), 2),
                    "is_one_product": 1 if st.get("is_one_product", True) else 0,
                    "sku_count": int(st.get("sku_count", 1)),
                    "store_type": st.get("store_type", "1 Sản phẩm (1 SP)"),
                    "source_origin": "extension_xray",
                    "copyright_status": "Đã quét qua Winner Hunter X-Ray Extension",
                    "image_url": st.get("image_url") or "https://archive.org/services/img/synchronological00adam",
                    "competitor_domain": dom,
                    "fb_brand_query": brand,
                    "fb_ads_status": (
                        f"Ad ID {body['ad_archive_id']} ({body.get('collation_count', 1)} variants)"
                        if body.get("ad_archive_id")
                        else f'Bấm soi tên "{brand}"'
                    ),
                    "google_search_ads": "Kiểm tra Google Ads",
                    "google_shopping_ads": f"${disp_price:.2f}",
                    "shopping_price": f"${disp_price:.2f}",
                    "est_monthly_revenue": st.get("est_monthly_revenue", "$25,000 – $65,000"),
                    "primary_market": st.get("country_code") or "US",
                    "total_volume": 3500,
                    "avg_cpc": 1.35,
                    "win_score": 92 if st.get("is_one_product", True) else 82,
                    "upsell_blueprint": f"{tech_note} Giá bán ${disp_price:.2f} ({st['format_label']}).",
                    "keywords": [
                        {"keyword": f"{brand.lower()}", "kw_type": "Chính", "volume": 3500, "cpc": 1.35, "market": "US"}
                    ],
                }
                adams_score, _ = compute_adams_similarity(record)
                record["adams_similarity_score"] = adams_score
                with get_conn() as conn:
                    cid = upsert_candidate(conn, record)
                    conn.commit()
                return self._send_json({
                    "ok": True,
                    "candidate_id": cid,
                    "domain": dom,
                    "adams_similarity_score": adams_score,
                    "platform": plat_name,
                    "theme": theme,
                    "installed_apps": apps,
                })

            if path == "/api/top1-run-multi-agent":
                body = self._read_json()
                cid_raw = str(body.get("candidate_id") or body.get("slug") or "").strip()
                currency = str(body.get("currency") or "SGD").upper().strip()
                custom_negs = body.get("custom_negatives")
                candidate = load_candidate_from_db(cid_raw) if cid_raw and cid_raw != "0" else None
                plan = run_multi_agent_research_and_plan(
                    candidate=candidate,
                    currency=currency,
                    custom_negatives=custom_negs if isinstance(custom_negs, list) else None,
                )
                export_summary = export_all_campaign_artifacts(candidate=candidate, currency=currency)
                return self._send_json({
                    "ok": True,
                    "currency": currency,
                    "plan": plan,
                    "blueprint": export_summary["blueprint"],
                    "guardian_script_js": generate_top1_guardian_script_js(),
                    "shopify_pixel_js": generate_shopify_custom_pixel_js(),
                    "gmc_feed_tsv": generate_gmc_shopping_feed_tsv(candidate=candidate),
                    "negative_shield_txt": generate_negative_shield_txt(export_summary["blueprint"]),
                    "exported_files": export_summary["files"],
                    "export_stats": export_summary["stats"],
                })

            if path == "/api/top1-check-negatives":
                body = self._read_json()
                pos_kws = body.get("positive_keywords") or [k["keyword"] for k in GKP_MULTI_GEO_VERIFIED_KEYWORDS]
                neg_kws = body.get("negative_keywords") or []
                if isinstance(neg_kws, str):
                    neg_kws = [x.strip() for x in re.split(r"[\n,;]+", neg_kws) if x.strip()]
                result = detect_negative_conflicts(pos_kws, neg_kws)
                return self._send_json({"ok": True, "audit": result})

            if path == "/api/check-copyright":
                body = self._read_json()
                cid = int(body.get("candidate_id") or 0)
                if cid > 0:
                    conn = get_conn()
                    try:
                        row = conn.execute("SELECT * FROM candidates WHERE id = ?", (cid,)).fetchone()
                        if not row:
                            return self._send_json({"ok": False, "error": "Không tìm thấy sản phẩm"}, status=404)
                        cand = dict(row)
                        if body.get("domain"):
                            cand["competitor_domain"] = str(body["domain"]).strip()
                        if body.get("title"):
                            cand["title"] = str(body["title"]).strip()
                        if body.get("pub_year"):
                            cand["pub_year"] = str(body["pub_year"]).strip()
                        info = inspect_copyright_status(cand, fetch_live=True)
                        new_tier = info.get("copyright_tier") or cand.get("copyright_tier") or "clean_self_package"
                        new_year = int(
                            info.get("pub_year_num")
                            if info.get("pub_year_num") is not None
                            else (cand.get("pub_year_num") or 0)
                        )
                        new_badge = info.get("copyright_badge_label") or cand.get("copyright_badge_label") or "Tự đóng gói · Sạch"
                        new_status = info.get("copyright_detail") or new_badge or cand.get("copyright_status") or ""
                        conn.execute(
                            """
                            UPDATE candidates
                            SET copyright_tier = ?, pub_year_num = ?, copyright_badge_label = ?, copyright_status = ?
                            WHERE id = ?
                            """,
                            (new_tier, new_year, new_badge, new_status, cid),
                        )
                        conn.commit()
                    finally:
                        conn.close()
                else:
                    domain_val = str(body.get("domain") or body.get("competitor_domain") or "").strip()
                    title_val = str(body.get("title") or "").strip()
                    if not domain_val and not title_val:
                        return self._send_json(
                            {"ok": False, "error": "Thiếu candidate_id hoặc domain/title"}, status=400
                        )
                    probe_cand = {
                        "competitor_domain": domain_val,
                        "title": title_val,
                        "author": str(body.get("author") or "").strip(),
                        "pub_year": str(body.get("pub_year") or "").strip(),
                        "copyright_status": str(body.get("copyright_status") or "").strip(),
                        "product_form": str(body.get("product_form") or "").strip(),
                    }
                    info = inspect_copyright_status(probe_cand, fetch_live=True)
                return self._send_json({
                    "ok": True,
                    "result": info,
                    "items": list_all_candidates(),
                })

            if path == "/api/toggle-star":
                body = self._read_json()
                cid = int(body.get("candidate_id") or 0)
                if cid <= 0:
                    return self._send_json({"ok": False, "error": "Thiếu candidate_id"}, status=400)
                conn = get_conn()
                try:
                    row = conn.execute(
                        "SELECT id, COALESCE(is_starred, 0) AS is_starred FROM candidates WHERE id = ?",
                        (cid,),
                    ).fetchone()
                    if not row:
                        return self._send_json({"ok": False, "error": "Không tìm thấy sản phẩm"}, status=404)
                    new_star = 0 if int(row["is_starred"] or 0) == 1 else 1
                    conn.execute("UPDATE candidates SET is_starred = ? WHERE id = ?", (new_star, cid))
                    conn.commit()
                finally:
                    conn.close()
                return self._send_json({
                    "ok": True,
                    "candidate_id": cid,
                    "is_starred": new_star,
                    "items": list_all_candidates(),
                })

        except Exception as exc:
            return self._send_json({"error": str(exc)}, status=500)

        self.send_error(404, "Unknown endpoint")

    def do_DELETE(self):
        path = urllib.parse.urlparse(self.path).path
        m = re.match(r"^/api/candidates/(\d+)$", path)
        if not m:
            return self.send_error(404, "Not found")
        cid = int(m.group(1))
        try:
            with get_conn() as conn:
                conn.execute("DELETE FROM keywords WHERE candidate_id = ?", (cid,))
                conn.execute("DELETE FROM candidates WHERE id = ?", (cid,))
                conn.commit()
            return self._send_json({"ok": True, "deleted": cid, "items": list_all_candidates()})
        except Exception as exc:
            return self._send_json({"error": str(exc)}, status=500)


def main():
    init_db()
    port = int(os.environ.get("HUNTER_PORT", "8765"))
    server = ThreadingHTTPServer(("127.0.0.1", port), HunterHandler)
    url = f"http://127.0.0.1:{port}"
    print(f"Dropship Google Ads Hunter v4.0 running at {url}")
    if "--no-browser" not in sys.argv:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()


if __name__ == "__main__":
    main()
