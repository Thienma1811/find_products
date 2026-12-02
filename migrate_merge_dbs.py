# -*- coding: utf-8 -*-
"""
Unified Master Database Migration & Merger (`migrate_merge_dbs.py`).
Merges all records from:
  - data/hunter.db (v1)
  - data/hunter_v2.db (v2)
  - data/hunter_v3_oneproduct.db (v3)
  - SEED_CANDIDATES (seed_data.py)
  - ADAMS_SIMILAR_SEED_WAVE (adams_hunter.py)
into `data/hunter_master.db` without losing a single candidate, restores all `generated_sites/*` preview links,
applies accurate 4-tier `product_form` classifications (`KNOWN_PRODUCT_FORM_MAP`), computes `adams_similarity_score`,
and populates the 8-layer `analysis_json` for every record.
"""

import json
import re
import sqlite3
from pathlib import Path

from adams_hunter import ADAMS_SIMILAR_SEED_WAVE, KNOWN_PRODUCT_FORM_MAP, compute_adams_similarity
from ai_brain import build_baseline_analysis
from copyright_checker import inspect_copyright_status
from harvester import classify_product_form
from seed_data import SEED_CANDIDATES


MASTER_SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT UNIQUE,
    title TEXT NOT NULL,
    author TEXT,
    pub_year TEXT,
    niche TEXT,
    product_form TEXT DEFAULT 'hybrid_physical_dominant',
    format_type TEXT DEFAULT 'hybrid',
    format_label TEXT DEFAULT 'Vật lý mạnh + PDF (~$6.0)',
    physical_strength_note TEXT DEFAULT '',
    unit_cost_est REAL DEFAULT 6.0,
    cost_tier TEXT DEFAULT 'low',
    sale_price REAL DEFAULT 39.99,
    max_bundle_price REAL DEFAULT 59.99,
    target_aov REAL DEFAULT 50.0,
    is_one_product INTEGER DEFAULT 1,
    sku_count INTEGER DEFAULT 1,
    store_type TEXT DEFAULT '1 Sản phẩm (1 SP)',
    store_scope TEXT DEFAULT 'one_product_strict',
    source_origin TEXT DEFAULT 'curated',
    adams_similarity_score INTEGER DEFAULT 85,
    volume_source TEXT DEFAULT 'estimated',
    similarweb_monthly_visits INTEGER DEFAULT 0,
    analysis_json TEXT DEFAULT '{}',
    copyright_status TEXT,
    image_url TEXT,
    competitor_domain TEXT,
    other_competitors TEXT,
    fb_brand_query TEXT,
    fb_ads_status TEXT,
    gads_ar_id TEXT DEFAULT '',
    gads_advertiser TEXT DEFAULT '',
    google_search_ads TEXT,
    google_shopping_ads TEXT,
    shopping_price TEXT,
    est_monthly_revenue TEXT,
    primary_market TEXT DEFAULT 'US',
    total_volume INTEGER DEFAULT 0,
    avg_cpc REAL DEFAULT 0,
    win_score INTEGER DEFAULT 80,
    upsell_blueprint TEXT,
    local_site_path TEXT DEFAULT '',
    local_preview_url TEXT DEFAULT '',
    copyright_tier TEXT DEFAULT 'clean_self_package',
    pub_year_num INTEGER DEFAULT 0,
    copyright_badge_label TEXT DEFAULT 'Tự đóng gói · Sạch',
    is_starred INTEGER DEFAULT 0,
    priority_rank INTEGER DEFAULT 99,
    launch_wave TEXT DEFAULT 'Đợt 3',
    usps_tube_surcharge INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS keywords (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    candidate_id INTEGER NOT NULL,
    keyword TEXT NOT NULL,
    kw_type TEXT DEFAULT 'Chính',
    volume INTEGER DEFAULT 1000,
    cpc REAL DEFAULT 1.0,
    market TEXT DEFAULT 'US',
    FOREIGN KEY(candidate_id) REFERENCES candidates(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT
);

CREATE TABLE IF NOT EXISTS scanned_domains (
    domain TEXT PRIMARY KEY,
    scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
"""


def normalize_domain_key(domain: str, slug: str = "") -> str:
    d = (domain or "").strip().lower().removeprefix("https://").removeprefix("http://").removeprefix("www.").rstrip("/")
    if not d or d.startswith("archive.org"):
        return f"slug:{slug.strip().lower()}"
    # Wait: stantaylor.com in v1 had 2 reference rows; merge by domain so we keep the richest record per domain,
    # unless it's archive.org where each identifier is a distinct work.
    return f"dom:{d.split('/')[0]}"


def enrich_and_classify_record(rec: dict, origin_tag: str = "curated") -> dict:
    item = dict(rec)
    dom = (item.get("competitor_domain") or "").strip().lower().removeprefix("https://").removeprefix("http://").removeprefix("www.").split("/")[0]

    if dom in KNOWN_PRODUCT_FORM_MAP:
        pform, ftype, flabel, pnote, ucost = KNOWN_PRODUCT_FORM_MAP[dom]
        item["product_form"] = pform
        item["format_type"] = ftype
        item["format_label"] = flabel
        item["physical_strength_note"] = pnote
        item["unit_cost_est"] = ucost
        item["cost_tier"] = "zero" if ucost == 0 else ("low" if ucost <= 8.5 else "medium")
    elif not item.get("product_form"):
        cls = classify_product_form(item.get("title", ""), f"{item.get('format_label', '')} {item.get('upsell_blueprint', '')}", [])
        # Preserve explicit chart type from legacy records
        if item.get("format_type") == "chart":
            item["product_form"] = "physical_chart"
            item["format_label"] = item.get("format_label") or "Biểu đồ khổ lớn (~$6.5)"
            item["physical_strength_note"] = (
                item.get("physical_strength_note")
                or "Biểu đồ / Bản in khổ lớn vật lý là sản phẩm chủ lực (chuẩn gốc Adams Map)."
            )
            if float(item.get("unit_cost_est") or 0) <= 0:
                item["unit_cost_est"] = 6.5
                item["cost_tier"] = "low"
        else:
            item.update(cls)

    sku_count = int(item.get("sku_count") or 1)
    is_one = int(item.get("is_one_product", 1 if sku_count <= 8 else 0))
    if dom in ("masterbooks.com", "intelligentchange.com", "thefutur.com", "stay-fit-mom.myshopify.com", "lillie-eats-and-tells-shop.myshopify.com", "kjv1611.org", "clarencelarkinbooks.com", "acupunctureproducts.com"):
        if sku_count <= 1:
            sku_count = 12
        is_one = 0
        item["store_type"] = f"Nhiều sản phẩm ({sku_count}+ SP)"
        item["store_scope"] = "multi_sku_catalog"
    elif (item.get("competitor_domain") or "").startswith("archive.org"):
        item["store_scope"] = "pd_raw_archive"
        item["store_type"] = "Nguồn Public Domain (<1931)"
    elif sku_count == 1:
        item["store_scope"] = "one_product_strict"
        item["store_type"] = "1 Sản phẩm (1 SP)"
    elif is_one:
        item["store_scope"] = "one_product_bundle"
        item["store_type"] = f"1 Sản phẩm ({sku_count} SP)"
    else:
        item["store_scope"] = "multi_sku_catalog"
        item["store_type"] = f"Nhiều sản phẩm ({sku_count}+ SP)"

    item["sku_count"] = sku_count
    item["is_one_product"] = is_one
    item["source_origin"] = item.get("source_origin") or origin_tag

    # Populate v4.2 copyright & priority defaults if missing
    if not item.get("copyright_tier"):
        cp_info = inspect_copyright_status(item, fetch_live=False)
        item["copyright_tier"] = cp_info.get("copyright_tier", "clean_self_package")
        item["pub_year_num"] = int(item.get("pub_year_num") or cp_info.get("pub_year_num") or 0)
        item["copyright_badge_label"] = item.get("copyright_badge_label") or cp_info.get("copyright_badge_label") or "Tự đóng gói · Sạch"
    else:
        item["pub_year_num"] = int(item.get("pub_year_num") or 0)
        item["copyright_badge_label"] = item.get("copyright_badge_label") or "Tự đóng gói · Sạch"

    item["is_starred"] = int(item.get("is_starred") or 0)
    item["priority_rank"] = int(item.get("priority_rank") or 99)
    item["launch_wave"] = item.get("launch_wave") or "Đợt 3"
    item["usps_tube_surcharge"] = int(item.get("usps_tube_surcharge") or 0)

    adams_score, _ = compute_adams_similarity(item)
    item["adams_similarity_score"] = adams_score

    # Populate 8-layer deep analysis JSON if empty or missing keys
    existing_analysis = item.get("analysis_json")
    needs_build = True
    if existing_analysis and isinstance(existing_analysis, str) and len(existing_analysis) > 40:
        try:
            parsed = json.loads(existing_analysis)
            if "product_teardown" in parsed and "adams_fit_verdict" in parsed:
                needs_build = False
        except Exception:
            pass
    if needs_build:
        item["analysis_json"] = json.dumps(build_baseline_analysis(item), ensure_ascii=False)

    return item


def _load_db_records(db_path: Path, origin_tag: str) -> list[dict]:
    if not db_path.exists():
        return []
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute("SELECT * FROM candidates").fetchall()
        out = []
        for r in rows:
            d = dict(r)
            try:
                kws = conn.execute(
                    "SELECT keyword, kw_type, volume, cpc, market FROM keywords WHERE candidate_id = ?",
                    (d["id"],),
                ).fetchall()
                d["keywords"] = [dict(k) for k in kws]
            except Exception:
                d["keywords"] = []
            d["source_origin"] = d.get("source_origin") or origin_tag
            out.append(d)
        return out
    finally:
        conn.close()


def _pick_richest(existing: dict, incoming: dict) -> dict:
    """Merge two records for the same domain/slug, preserving the richest fields (gads_ar_id, higher price, keywords, local_site_path)."""
    merged = dict(existing)
    for k, v in incoming.items():
        if k == "keywords":
            kw_map = {x["keyword"].lower(): x for x in (merged.get("keywords") or [])}
            for x in (v or []):
                kw_map[x["keyword"].lower()] = x
            merged["keywords"] = list(kw_map.values())
        elif k in ("gads_ar_id", "gads_advertiser", "local_site_path", "local_preview_url", "image_url"):
            if v and (not merged.get(k) or "archive.org/services/img/synchronological00adam" in str(merged.get(k, ""))):
                merged[k] = v
        elif k in ("sale_price", "max_bundle_price", "total_volume", "win_score", "sku_count", "is_starred"):
            if float(v or 0) > float(merged.get(k) or 0):
                merged[k] = v
        elif k == "priority_rank":
            cur_rank = int(merged.get(k) or 99)
            inc_rank = int(v or 99)
            if inc_rank < cur_rank:
                merged[k] = inc_rank
        elif k == "google_search_ads":
            if v and ("Live (" in str(v) or not merged.get(k)):
                merged[k] = v
        elif not merged.get(k) and v:
            merged[k] = v
    # Prefer cleaner title without "[Case Mẫu Sheet ...]" prefix if available
    if merged.get("title", "").startswith("[Case Mẫu") and not incoming.get("title", "").startswith("[Case Mẫu"):
        if incoming.get("title"):
            merged["title"] = incoming["title"]
            merged["slug"] = incoming.get("slug") or merged["slug"]
    return merged


def merge_legacy_databases(
    data_dir: Path,
    generated_dir: Path,
    target_db: Path,
    include_wave_v4: bool = True,
) -> dict:
    """Merge hunter.db, hunter_v2.db, hunter_v3_oneproduct.db, and optional Wave v4 into target_db."""
    data_dir.mkdir(parents=True, exist_ok=True)
    v1_rows = _load_db_records(data_dir / "hunter.db", "legacy_v1")
    v2_rows = _load_db_records(data_dir / "hunter_v2.db", "legacy_v2")
    v3_rows = _load_db_records(data_dir / "hunter_v3_oneproduct.db", "oneproduct_v3")
    existing_master_rows = _load_db_records(target_db, "master_existing") if target_db.exists() else []

    by_key: dict[str, dict] = {}
    for batch in (v1_rows, v2_rows, v3_rows, existing_master_rows):
        for rec in batch:
            key = normalize_domain_key(rec.get("competitor_domain", ""), rec.get("slug", ""))
            if key in by_key:
                by_key[key] = _pick_richest(by_key[key], rec)
            else:
                by_key[key] = dict(rec)

    if include_wave_v4:
        for batch, tag in ((SEED_CANDIDATES, "oneproduct_v3"), (ADAMS_SIMILAR_SEED_WAVE, "adams_wave_v4")):
            for rec in batch:
                key = normalize_domain_key(rec.get("competitor_domain", ""), rec.get("slug", ""))
                if key in by_key:
                    by_key[key] = _pick_richest(by_key[key], rec)
                else:
                    by_key[key] = dict(rec, source_origin=rec.get("source_origin") or tag)

    # Restore local_site_path & local_preview_url from generated_sites/<slug>/index.html
    restored_sites = 0
    available_sites = {}
    if generated_dir.exists():
        for sub in generated_dir.iterdir():
            idx_file = sub / "index.html"
            if sub.is_dir() and idx_file.exists():
                available_sites[sub.name.lower()] = (str(idx_file.resolve()), f"/generated/{sub.name}/index.html")

    final_records = []
    used_slugs = set()
    for _, raw_rec in by_key.items():
        rec = enrich_and_classify_record(raw_rec, raw_rec.get("source_origin") or "curated")
        base_slug = re.sub(r"[^a-z0-9-]+", "-", (rec.get("slug") or "item").lower()).strip("-") or "item"
        slug = base_slug
        counter = 2
        while slug in used_slugs:
            slug = f"{base_slug}-{counter}"
            counter += 1
        used_slugs.add(slug)
        rec["slug"] = slug

        # Match generated_sites by slug or prefix
        matched_site = available_sites.get(slug)
        if not matched_site:
            for s_name, s_paths in available_sites.items():
                if s_name in slug or slug in s_name or (rec.get("competitor_domain") and s_name.split("-")[0] in rec.get("competitor_domain", "")):
                    matched_site = s_paths
                    break
        if matched_site:
            rec["local_site_path"], rec["local_preview_url"] = matched_site
            restored_sites += 1

        final_records.append(rec)

    conn = sqlite3.connect(target_db)
    conn.row_factory = sqlite3.Row
    try:
        conn.executescript(MASTER_SCHEMA_SQL)
        # Copy settings from any legacy DB if present
        for db_name in ("hunter.db", "hunter_v2.db", "hunter_v3_oneproduct.db"):
            p = data_dir / db_name
            if p.exists():
                c2 = sqlite3.connect(p)
                try:
                    for k, v in c2.execute("SELECT key, value FROM settings").fetchall():
                        if v:
                            conn.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", (k, v))
                except Exception:
                    pass
                finally:
                    c2.close()

        conn.execute("DELETE FROM keywords")
        conn.execute("DELETE FROM candidates")

        for item in final_records:
            kws = item.get("keywords") or []
            valid_kws = [k for k in kws if int(k.get("volume", 0)) >= 1000]
            total_vol = sum(int(k["volume"]) for k in valid_kws) if valid_kws else int(item.get("total_volume") or 0)
            avg_cpc = (
                round(sum(float(k["cpc"]) for k in valid_kws) / len(valid_kws), 2)
                if valid_kws
                else float(item.get("avg_cpc") or 0.0)
            )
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
                    float(item.get("unit_cost_est") or 0.0),
                    item.get("cost_tier", "low"),
                    float(item.get("sale_price") or 39.99),
                    float(item.get("max_bundle_price") or item.get("sale_price") or 39.99),
                    float(item.get("target_aov") or 50.0),
                    int(item.get("is_one_product", 1)),
                    int(item.get("sku_count") or 1),
                    item.get("store_type", "1 Sản phẩm (1 SP)"),
                    item.get("store_scope", "one_product_strict"),
                    item.get("source_origin", "curated"),
                    int(item.get("adams_similarity_score") or 85),
                    item.get("volume_source", "estimated"),
                    int(item.get("similarweb_monthly_visits") or 0),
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
                    int(item.get("win_score") or 85),
                    item.get("upsell_blueprint", ""),
                    item.get("local_site_path", ""),
                    item.get("local_preview_url", ""),
                    item.get("copyright_tier", "clean_self_package"),
                    int(item.get("pub_year_num") or 0),
                    item.get("copyright_badge_label", "Tự đóng gói · Sạch"),
                    int(item.get("is_starred") or 0),
                    int(item.get("priority_rank") or 99),
                    item.get("launch_wave", "Đợt 3"),
                    int(item.get("usps_tube_surcharge") or 0),
                ),
            )
            cid = cur.lastrowid
            for k in valid_kws:
                conn.execute(
                    "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
                    (
                        cid,
                        k["keyword"],
                        k.get("kw_type", "Chính"),
                        int(k["volume"]),
                        float(k["cpc"]),
                        k.get("market", "US"),
                    ),
                )
        conn.commit()
    finally:
        conn.close()

    return {
        "merged_total": len(final_records),
        "from_v1": len(v1_rows),
        "from_v2": len(v2_rows),
        "from_v3": len(v3_rows),
        "restored_local_sites": restored_sites,
    }


if __name__ == "__main__":
    base = Path(__file__).resolve().parent
    res = merge_legacy_databases(base / "data", base / "generated_sites", base / "data" / "hunter_master.db", include_wave_v4=True)
    print("MIGRATION_COMPLETE:", json.dumps(res, ensure_ascii=False))
