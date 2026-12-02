# Worker 5 Technical Specification — Tool Schema, TrendTrack & DB Integration (`forgottenapothecarybook.com`)

**Target Domain**: `https://www.forgottenapothecarybook.com/` (`forgottenapothecarybook.com`)  
**Workspace**: `d:\3. Drop\dropship-ads-hunter`  
**Database Inspected (Read-Only)**: `data/hunter_master.db` (`MAX(id) = 78`, `COUNT(*) = 78`)  
**Reference Rows Inspected**: `id=5` (`lostbookofherbalremedies.com`), `id=15` (`forgottenhomeapothecary.com`), `id=36` (`foragersguide.com`)

---

## 1. Database Schema & Record Placement (`id=79` vs `id=15`)

### 1.1 Exact `candidates` Table Schema (50 Columns)
Source: `MASTER_SCHEMA_SQL` (`migrate_merge_dbs.py#L28-L79`) + `V42_ALTER_SPECS` (`update_verified_v42_db.py#L32-L40`, `server.py#L92-L108`) verified via `PRAGMA table_info(candidates)` on `data/hunter_master.db`.

| Cid | Column Name | SQLite Type | Not Null | Default | PK | Purpose / Serialization Note |
|---:|---|---|:---:|---|:---:|---|
| 0 | `id` | `INTEGER` | 0 | `None` | 1 | `PRIMARY KEY AUTOINCREMENT`; next row = `79` |
| 1 | `slug` | `TEXT` | 0 | `None` | 0 | `UNIQUE`; e.g. `forgotten-apothecary-book` (or `live-forgottenapothecarybook-com`) |
| 2 | `title` | `TEXT` | 1 | `None` | 0 | Product/offer headline shown in Column 1 & Drawer |
| 3 | `author` | `TEXT` | 0 | `None` | 0 | Brand/author + store note (see Bug §3.1 on `Culpeper`/`1814`) |
| 4 | `pub_year` | `TEXT` | 0 | `None` | 0 | Human-readable edition/copyright note |
| 5 | `niche` | `TEXT` | 0 | `None` | 0 | e.g. `Thảo dược & Y học tự nhiên` (matches `id=15`, `id=36`) |
| 6 | `product_form` | `TEXT` | 0 | `'hybrid_physical_dominant'` | 0 | `physical_chart` \| `hybrid_physical_dominant` \| `physical_book_kit` \| `digital_only_pdf` |
| 7 | `format_type` | `TEXT` | 0 | `'hybrid'` | 0 | `chart` \| `hybrid` \| `book` \| `pdf` |
| 8 | `format_label` | `TEXT` | 0 | `'Vật lý mạnh + PDF (~$6.0)'` | 0 | Short form/COGS label |
| 9 | `physical_strength_note` | `TEXT` | 0 | `''` | 0 | Tooltip & Layer 1 teardown appendix |
| 10 | `unit_cost_est` | `REAL` | 0 | `6.0` | 0 | Estimated print+pack COGS in USD (`0.0` for digital-only, `5.8` for herbal book) |
| 11 | `cost_tier` | `TEXT` | 0 | `'low'` | 0 | `zero` \| `low` \| `medium` |
| 12 | `sale_price` | `REAL` | 0 | `39.99` | 0 | Front-end offer price (USD) |
| 13 | `max_bundle_price` | `REAL` | 0 | `59.99` | 0 | Highest bundle/upsell tier price (USD) |
| 14 | `target_aov` | `REAL` | 0 | `50.0` | 0 | Target AOV used by `build_baseline_analysis` & `/api/estimate-revenue` |
| 15 | `is_one_product` | `INTEGER` | 0 | `1` | 0 | `1` if `sku_count <= 8`, else `0` |
| 16 | `sku_count` | `INTEGER` | 0 | `1` | 0 | Storefront SKU count |
| 17 | `store_type` | `TEXT` | 0 | `'1 Sản phẩm (1 SP)'` | 0 | UI pill label |
| 18 | `store_scope` | `TEXT` | 0 | `'one_product_strict'` | 0 | `one_product_strict` \| `one_product_bundle` \| `multi_sku_catalog` \| `pd_raw_archive` |
| 19 | `source_origin` | `TEXT` | 0 | `'curated'` | 0 | `curated` \| `live_hunt` \| `ai_discovered` \| `extension_xray` \| `ia_harvest` |
| 20 | `adams_similarity_score` | `INTEGER` | 0 | `85` | 0 | Output of `compute_adams_similarity(candidate)` (`0–100`) |
| 21 | `volume_source` | `TEXT` | 0 | `'estimated'` | 0 | `'estimated'` \| `'gkp_csv'` \| `'gads_api'` |
| 22 | `similarweb_monthly_visits` | `INTEGER` | 0 | `0` | 0 | Used by `compute_trendtrack_pro_metrics` when `> 0` |
| 23 | `analysis_json` | `TEXT` | 0 | `'{}'` | 0 | JSON serialized 8-layer `ai_brain` payload; parsed as `d["analysis"]` |
| 24 | `copyright_status` | `TEXT` | 0 | `None` | 0 | Short copyright/PD note (parsed by `ai_brain.py` & `adams_hunter.py`) |
| 25 | `image_url` | `TEXT` | 0 | `None` | 0 | Thumbnail URL in Column 1 & Drawer Hero |
| 26 | `competitor_domain` | `TEXT` | 0 | `None` | 0 | Bare domain (`forgottenapothecarybook.com`) |
| 27 | `other_competitors` | `TEXT` | 0 | `None` | 0 | Cross-reference domains (e.g. `forgottenhomeapothecary.com`) |
| 28 | `fb_brand_query` | `TEXT` | 0 | `None` | 0 | Exact-phrase query for Meta Ad Library (`"Theo Tên ↗"`) |
| 29 | `fb_ads_status` | `TEXT` | 0 | `None` | 0 | Meta Ad Library status note |
| 30 | `gads_ar_id` | `TEXT` | 0 | `''` | 0 | Google Ads Transparency advertiser ID (`AR...`) |
| 31 | `gads_advertiser` | `TEXT` | 0 | `''` | 0 | Verified advertiser name |
| 32 | `google_search_ads` | `TEXT` | 0 | `None` | 0 | Search ads status (`"0 mẫu Live (Bỏ trống Search)"` triggers `open_search` view) |
| 33 | `google_shopping_ads` | `TEXT` | 0 | `None` | 0 | Shopping ads status |
| 34 | `shopping_price` | `TEXT` | 0 | `None` | 0 | Displayed price range string |
| 35 | `est_monthly_revenue` | `TEXT` | 0 | `None` | 0 | Monthly revenue range string |
| 36 | `primary_market` | `TEXT` | 0 | `'US'` | 0 | Market breakdown shown under Volume/CPC |
| 37 | `total_volume` | `INTEGER` | 0 | `0` | 0 | Sum of active keyword volumes |
| 38 | `avg_cpc` | `REAL` | 0 | `0` | 0 | Mean keyword CPC (USD) |
| 39 | `win_score` | `INTEGER` | 0 | `80` | 0 | Overall kèo score (`0–100`) |
| 40 | `upsell_blueprint` | `TEXT` | 0 | `None` | 0 | Funnel / clean-room packaging blueprint |
| 41 | `local_site_path` | `TEXT` | 0 | `''` | 0 | Generated local preview `.html` filesystem path |
| 42 | `local_preview_url` | `TEXT` | 0 | `''` | 0 | `/generated/<slug>/index.html` |
| 43 | `copyright_tier` | `TEXT` | 0 | `'clean_self_package'` | 0 | `'public_domain'` \| `'clean_self_package'` \| `'copyrighted_modern'` |
| 44 | `pub_year_num` | `INTEGER` | 0 | `0` | 0 | Numeric year (e.g. `1814`, `1919`, `2024`, `2026`, or `0`) |
| 45 | `copyright_badge_label` | `TEXT` | 0 | `'Tự đóng gói · Sạch'` | 0 | Badge text rendered in Column 2 & Drawer |
| 46 | `is_starred` | `INTEGER` | 0 | `0` | 0 | `1` = pinned to `★ Kèo Quan Tâm` |
| 47 | `priority_rank` | `INTEGER` | 0 | `99` | 0 | Numeric rank pill (`#1..#16`, `99` default) |
| 48 | `launch_wave` | `TEXT` | 0 | `'Đợt 3'` | 0 | `'Đợt 1'` \| `'Đợt 2'` \| `'Đợt 3'` |
| 49 | `usps_tube_surcharge` | `INTEGER` | 0 | `0` | 0 | `1` adds `+$10/order` USPS `>30"` tube fee in Drawer P&L |

### 1.2 Exact `keywords` Table Schema (7 Columns) + Serialization Filter
Source: `MASTER_SCHEMA_SQL` (`migrate_merge_dbs.py#L81-L90`), verified via `PRAGMA table_info(keywords)`.

| Cid | Column Name | SQLite Type | Not Null | Default | PK | Notes |
|---:|---|---|:---:|---|:---:|---|
| 0 | `id` | `INTEGER` | 0 | `None` | 1 | `PRIMARY KEY AUTOINCREMENT` |
| 1 | `candidate_id` | `INTEGER` | 1 | `None` | 0 | `FOREIGN KEY(candidate_id) REFERENCES candidates(id) ON DELETE CASCADE` |
| 2 | `keyword` | `TEXT` | 1 | `None` | 0 | Lowercase search query |
| 3 | `kw_type` | `TEXT` | 0 | `'Chính'` | 0 | e.g. `'Chính'`, `'Phụ'`, `'GKP Thật US (...)'` |
| 4 | `volume` | `INTEGER` | 0 | `1000` | 0 | Monthly search volume |
| 5 | `cpc` | `REAL` | 0 | `1.0` | 0 | CPC in USD |
| 6 | `market` | `TEXT` | 0 | `'US'` | 0 | Target geo |

**Critical Serialization & Ingestion Filter (`server.py`)**:
- `upsert_candidate` (`server.py#L157-L160`): keeps a keyword **only if** `int(k.get("volume", 0)) >= 1000 or "gkp" in str(k.get("kw_type", "")).lower()`.
- `list_all_candidates` (`server.py#L288-L291`): serializes `d["keywords"]` with `WHERE candidate_id = ? AND (volume >= 1000 OR kw_type LIKE '%GKP%') ORDER BY volume DESC`.
- **Implication for `id=79`**: Any exact-brand keyword with `< 1,000` monthly searches (common for newer book domains) **must** carry `"GKP"` in `kw_type` if verified via GKP, otherwise `upsert_candidate` and `list_all_candidates` will silently drop/hide it. (Note: `migrate_merge_dbs.py#L347` only checks `volume >= 1000` without the `GKP` exception.)

### 1.3 Should `forgottenapothecarybook.com` Be Inserted as `id=79` Distinct from `id=15`?
**Decision: YES — Insert as a distinct new record (`id=79`, `slug='forgotten-apothecary-book'`), NOT merged into `id=15` (`forgottenhomeapothecary.com`).**

**Technical Justification**:
1. **Domain-Level Identity Key**: `normalize_domain_key()` (`migrate_merge_dbs.py#L104-L110`) keys every non-Archive candidate by root domain (`dom:forgottenhomeapothecary.com` vs `dom:forgottenapothecarybook.com`). `server.py#L771-L775` and `#L933-L937` also deduplicate by `competitor_domain`.
2. **Independent Live Signals & API Isolation**: `id=15` tracks Nicole Apelian's *The Forgotten Home Apothecary* (`forgottenhomeapothecary.com` / `thelostskills.net` image, `92,000` est vol, keywords `id=63..67` led by `"forgotten home apothecary"` at `33,100`). `forgottenapothecarybook.com` is a separate storefront/brand with independent `/api/verify-row-live`, `/api/check-copyright`, `/api/trendtrack-shop-overview?domain=forgottenapothecarybook.com`, `/api/top1-autopilot?candidate_id=79`, `gads_ar_id`, `sale_price`, and `keywords`. Merging would destroy `id=15`'s benchmark data or conflate ad accounts.

**How `id=15`, `id=79`, `id=5`, and `id=36` Appear & Compare in the UI (`static/index.html`)**:
- **SQL & UI Default Ordering** (`server.py#L278-L283`, `static/index.html#L2208-L2215`): `is_starred DESC` → `priority_rank ASC` → `adams_similarity_score DESC` → `win_score DESC`.
  - `id=5` (`lostbookofherbalremedies.com` / *North American Edible & Medicinal Wild Plants Wall Chart*) and `id=36` (`foragersguide.com`) both sit in the starred cluster (`is_starred=1`, `priority_rank=12`, `launch_wave='Đợt 3'`), highlighted with amber star row background (`tr.row-starred`).
  - `id=15` (`forgottenhomeapothecary.com`) sits in the unstarred `Đợt 3` tier (`is_starred=0`, `priority_rank=99`, `adams_similarity_score=90`, `win_score=96`).
  - `id=79` (`forgottenapothecarybook.com`) with `is_starred=0, priority_rank=99, launch_wave='Đợt 3'` appears immediately adjacent to `id=15` (and other modern herbal benchmarks `id=30..34, 37, 38`), ordered between them by `adams_similarity_score DESC, win_score DESC`. Note: Column 1 renders `#${it.priority_rank}` (i.e. `#99`, not `#79`), while the Inspector Drawer header (`static/index.html#L2618`) displays `#99 (ID 79) · Khớp Adams <score>/100`.
- **Saved Views & Quick Filter Pills (`matchesView`, `static/index.html#L2101-L2119`)**:
  - `all`, `form_hybrid` (`Vật lý mạnh + PDF`), `one_product`, `one_sku_strict` (`Đúng 1 SP duy nhất`), `adams_fit` (if score ≥ 85): **both `id=15` and `id=79` appear side by side**; searching `"apothecary"` filters the grid to `id=15` and `id=79` for direct comparison of price, copyright badge, Search volume, GAds Live, Meta Ad Library, and Adams/Win scores.
  - `clean_legal` (`Sạch Bản Quyền`): **both `id=15` and `id=79` are excluded** (`copyright_tier === 'copyrighted_modern'`), while `id=5` (`PD 1919 · Sạch 100%`) remains visible as the legal PD herbal vehicle.

---

## 2. Exact JSON / Field Contracts & Recommended Metadata

### 2.1 `copyright_checker.py` — `inspect_copyright_status(candidate, fetch_live)`
Source: `copyright_checker.py#L610-L808`.

**Required Output Schema**:
```json
{
  "copyright_tier": "copyrighted_modern",
  "pub_year_num": 2026,
  "copyright_badge_label": "Có Bản Quyền (2026)",
  "copyright_detail": "SẢN PHẨM GỐC CỦA ĐỐI THỦ CÓ BẢN QUYỀN HIỆN ĐẠI...",
  "live_signals": [
    "© 2026 ... (from storefront HTML/Terms if fetch_live=True)"
  ],
  "check_urls": {
    "usco": "https://publicrecords.copyright.gov/search?query=...",
    "uspto": "https://tmsearch.uspto.gov/?q=...",
    "archive_pd": "https://archive.org/search?query=%28Culpeper%20Complete%20Herbal%201814%29%20AND%20year%3A%5B1700%20TO%201930%5D"
  }
}
```
- **Contract Rules**:
  - `copyright_tier` enum: `"public_domain"` | `"clean_self_package"` | `"copyrighted_modern"` (`_resolve_histomap_tier` only applies to 1931 works).
  - `pub_year_num`: `int` (`>= 1932` when modern notice/copyright year is known; `0` if undated modern brand). Never `< 1931` for `forgottenapothecarybook.com`.
  - `server.py#L1367-L1383` (`/api/check-copyright`): persists `copyright_tier`, `pub_year_num`, `copyright_badge_label`, and writes `copyright_detail` into `candidates.copyright_status`.
  - **Registry Integration Contract**: `forgottenapothecarybook.com` must be matched under `_VERIFIED_REGISTRY["modern_herbal_benchmarks"]` (alongside `forgottenhomeapothecary.com`) so `archive_query` points to `"Culpeper Complete Herbal 1814"` and `copyright_detail` explicitly directs clean-room pivoting to `Culpeper's Complete Herbal (1814 PD)` or `Edible & Medicinal Wild Plants (1919 PD)`.

### 2.2 `trendtrack_engine.py` — `/api/trendtrack-shop-overview` & `compute_trendtrack_pro_metrics`
Source: `server.py#L360-L513`, `trendtrack_engine.py#L694-L800`, `#L947-L1333`.

**Endpoint Response Contract (`build_trendtrack_shop_overview`)**:
- Top-level keys: `ok` (`bool`), `domain` (`str`), `is_tracked` (`bool`, `True` once `id=79` is in `candidates`), `store` (`dict`), `trustpilot` (`{rating, reviews, url}`), `traffic` (`dict`), `revenue` (`dict`), `advertising` (`dict`), `products` (`list[dict]`), `apps` (`list[dict]`), `pixels` (`list[str]`), `similar_shops` (`list[dict]`), `brandback` (`dict`).
- **`store` sub-object**: `domain`, `brand_name`, `title`, `description`, `favicon`, `image_url`, `is_shopify`, `platform_key`, `platform_name`, `myshopify_domain`, `theme_name`, `created_at`, `country_code`, `currency`, `niche`, `product_form`, `format_label`, `sale_price`, `max_bundle_price`, `product_count`, `socials`, `fonts`, `gads_advertiser`, `gads_ar_id`.
- **`metrics` (`compute_trendtrack_pro_metrics`)**:
  - `traffic`: `monthly_visits`, `monthly_visits_fmt`, `traffic_change_pct`, `months` (6 labels), `monthly_series` (6 ints), `monthly_series_fmt`, `top_countries` (`[{code, name, share}]`).
  - `revenue`: `est_monthly_revenue`, `est_monthly_revenue_fmt`, `est_daily_revenue`, `est_daily_revenue_fmt`, `est_monthly_orders`, `est_daily_orders`, `aov_used`, `cvr_used_pct`, `months`, `monthly_series`, `monthly_series_fmt`.
  - `advertising`: `meta`, `google`, `tiktok` (each `{active_ads, total_ads, growth_pct, ads_launched_30d, est_monthly_spend, est_monthly_spend_fmt, est_daily_spend_fmt, series[12], library_url}`), plus `total_active_ads`, `ads_launched_30d`, `est_monthly_ad_spend`, `est_daily_ad_spend`, `target_countries`, `series_labels`.
- **Priority Chain for Traffic Estimation**:
  1. `override_monthly_visits > 0` (Explorer calibration bar)
  2. `KNOWN_STORE_PROFILES[domain]["monthly_visits"]`
  3. `db_candidate["similarweb_monthly_visits"] > 0`
  4. Deterministic heuristic fallback (`28,000 + gads_live_count*1450 + min(kw_vol*4, 180000) + apps*3800 + pixels*5200 + min(sku_count,250)*420 + trustpilot_reviews*850`, scaled by `_deterministic_jitter`).

### 2.3 `ai_brain.py` & `adams_hunter.py` — `analysis_json` & `compute_adams_similarity`
Source: `ai_brain.py#L17-L205`, `adams_hunter.py#L385-L485`.

**`analysis_json` Strict 8-Key Contract (`REQUIRED_ANALYSIS_KEYS`)**:
1. `product_teardown`: `str` — physical vs. PDF revenue split, price, bundle max, COGS, `physical_strength_note`
2. `adams_fit_verdict`: `str` — `compute_adams_similarity` score `/100` + top 4 scoring reasons
3. `strengths`: `list[str]` (3–4 items) — funnel focus, gross margin/break-even CPA, search volume/CPC, live GAds proof (if `gads_ar_id` non-empty)
4. `weaknesses_and_attack`: `list[str]` (3 items) — UX/zoom gap, Google Search/Shopping arbitrage angle, 3-tier cart + Order Bump attack
5. `ad_platforms`: `dict` with exact 5 keys: `google_search`, `google_shopping`, `meta_fb_ig`, `tiktok_reels`, `youtube_vsl_affiliate`
6. `target_audience`: `dict` with exact 3 keys: `demographics`, `buying_triggers`, `search_intent_profile`
7. `copyright_and_risk`: `str` — legal classification & clean-room playbook
8. `offer_and_upsell_plan`: `str` — 3-tier pricing + `$12.99` digital Order Bump (`$0` cost) targeting `target_aov >= $50`

**`compute_adams_similarity` 6-Axis Contract (Max 100 pts)**:
1. One-Product Focus (`20`): `sku_count == 1` → `+20`; `is_one_product and sku_count <= 5` → `+17`; `<= 8` → `+13`; else `+4`
2. Form & Low-COGS (`20`): `physical_chart` → `+20`; `digital_only_pdf` → `+18`; `hybrid_physical_dominant and unit_cost_est <= 8.5` → `+17`; `cost/price <= 0.30` → `+14`; else `+7`
3. Search Demand (`20`): `total_volume >= 35000` → `+20`; `>= 12000` → `+18`; `>= 3500` → `+14`; `>= 1000` → `+10`; else `+3`
4. GAds Arbitrage & CPC (`15`): `("0 mẫu"|"bỏ trống") in google_search_ads and avg_cpc <= 2.2` → `+15`; `gads_ar_id and avg_cpc <= 2.3` → `+14`; `avg_cpc <= 2.5` → `+12`; else `+6`
5. AOV Headroom (`15`): `sale_price >= 37.0 and (max_bundle_price >= 65.0 or target_aov >= 50.0)` → `+15`; `>= 35.0` → `+12`; else `+4`
6. Copyright Cleanliness (`10`): PD cue → `+10`; self-package / `physical_chart` → `+9`; else `+6`

### 2.4 Recommended DB Values for `forgottenapothecarybook.com` (`id=79`)

| Field | Recommended Value | Rationale |
|---|---|---|
| `priority_rank` | **`99`** (conditional **`12`**) | Matches `id=15` (`forgottenhomeapothecary.com`, rank `99`) and modern herbal benchmarks `id=30..34, 37, 38` (`99`). Reserve `12` only if GKP/GAds audit justifies promoting it into the starred herbal cluster alongside `id=5` & `id=36`. |
| `launch_wave` | **`"Đợt 3"`** | All herbal and `copyrighted_modern` funnel benchmarks sit in `Đợt 3` (`update_verified_v42_db.py#L54-L59`). `Đợt 1` is strictly reserved for clean PD/self-package launches (`id=1, 2, 14, 8, 59, 3, 18, 45, 60`). |
| `is_starred` | **`0`** (conditional **`1`**) | Keeps `★ Kèo Quan Tâm` focused on the curated shortlist (`#7–#16`) without duplicating `id=15` (`is_starred=0`); promote to `1` only if live GAds arbitrage + GKP volume outperforms `id=15`/`id=36`. |
| `copyright_tier` | **`"copyrighted_modern"`** | Contemporary commercial book/funnel (`forgottenapothecarybook.com`), not pre-1931 PD. Cannot be cloned directly; serves as funnel/pricing blueprint for a clean-room `Culpeper (1814 PD)` or `Wild Plants (1919 PD)` herbal offer. |

---

## 3. Subtle Bugs & Gaps Found When Handling `forgottenapothecarybook.com`

### Bug 1 — `copyright_checker.py`: False-Positive `PD 1814` Misclassification on Reference Text
- **Location**: `copyright_checker.py#L641`, `#L656-L658`, `#L253-L267`, `#L381-L412`.
- **Mechanism**:
  - `primary_bag = f"{slug} {title} {author} {pub_year_str}".lower()` (`#L641`).
  - Line `#L656-L658` checks `elif any(k in primary_bag for k in ("culpeper", "complete herbal", "1814")):` and only blocks escalation to `culpeper_1814` (`public_domain`, `pub_year_num=1814`) if `dom not in _MODERN_BENCHMARK_DOMAINS and "forgottenhomeapothecary" not in dom`.
  - `id=15` carries `"Đối chiếu PD: Culpeper Complete Herbal (1814)"` in `author` and survives **only** because of `"forgottenhomeapothecary" not in dom`.
  - **Verified dry-run behavior**: Passing `forgottenapothecarybook.com` with `"Culpeper"` or `"1814"` anywhere in `title`/`author`/`pub_year`/`slug` triggers `culpeper_1814`, wrongly returning `copyright_tier = "public_domain"`, `pub_year_num = 1814`, `copyright_badge_label = "PD 1814 · Sạch 100%"`.
  - Additionally, `forgottenapothecarybook.com` is absent from `_VERIFIED_REGISTRY["modern_herbal_benchmarks"]` (`#L254-L267`), so `archive_pd` link falls back to searching `"The Forgotten Apothecary"` instead of `"Culpeper Complete Herbal 1814"`.

### Bug 2 — `server.py`: `_match_and_apply_gkp_keywords` Steals Keywords for `id=79` into `id=15`
- **Location**: `server.py#L317-L330`.
- **Mechanism**:
  - `cands = conn.execute("SELECT id, title, competitor_domain, fb_brand_query FROM candidates").fetchall()` iterates in ascending `id` order (`id=15` before `id=79`).
  - Matching checks `if any(w in kw_text for w in words[:6]): best_cid = c["id"]; break`.
  - For `id=15`, `words[:6]` = `['forgotten', 'home', 'apothecary', 'lost', 'book', 'herbal']`. Any GKP CSV/API keyword containing `'forgotten'`, `'apothecary'`, or `'book'` (e.g., `"forgotten apothecary book"`) matches `id=15` first and immediately `break`s — **so GKP uploads via `/api/sync-gkp-inbox`, `/api/upload-gkp-csv`, or `/api/gads-api-fetch` can never route shared-stem keywords to `id=79`**.

### Bug 3 — `ai_brain.py` & `adams_hunter.py`: Copyright Axis & Layer 7 Check `copyright_status` Text Instead of `copyright_tier`
- **Location**: `ai_brain.py#L171-L186`, `adams_hunter.py#L473-L483`.
- **Mechanism**:
  - `ai_brain.py#L172`: `if "public domain" in cstatus.lower() or "1871" in cstatus.lower() or "1918" in cstatus.lower():` ignores `candidate["copyright_tier"]`. If `copyright_status` contains `"Public Domain"` as a comparative pivot note (e.g., `"Dùng Public Domain Culpeper 1814 thay thế"`), Layer 7 emits `【AN TOÀN BẢN QUYỀN 100% — PUBLIC DOMAIN】` and tells the operator they can run the title directly on Google Ads.
  - `adams_hunter.py#L475` similarly parses `copyright_status` text instead of `copyright_tier`, awarding `+10` PD points on comparative PD mentions while missing `"1814"` and `"1919"` on actual PD works if `"public domain"` isn't spelled out.

### Bug 4 — `ai_brain.py`: Vietnamese Niche Coupling & Stale Example Prompts in `build_baseline_analysis`
- **Location**: `ai_brain.py#L77-L80`, `#L146-L151`, `#L101`.
- **Mechanism**:
  - `target_audience` (`#L146`) triggers the Herbal/Homesteading persona **only** on `"thảo dược" in niche.lower() or "sinh tồn" in niche.lower()`. Records ingested via TrendTrack (`infer_store_niche`) or `/api/extension-ingest` receive English niche strings (`"Direct-to-Consumer (DTC)"`), falling through to the generic `else:` persona (`#L165`).
  - Even when triggered, `search_intent_profile` (`#L150`) hardcodes `'forgotten home apothecary book', 'sustain me barbara oneill', 'home doctor book'` instead of injecting `forgottenapothecarybook.com`'s own `fb_brand_query` / `keywords[0]`.
  - When `physical_strength_note` is empty (`""`), `product_teardown` (`#L79`) ends with a trailing space (`"...tăng biên lãi. "`).

### Bug 5 — `trendtrack_engine.py`: Zero Herbal Support in Niche Classifier, Similar Shops & Inflated Fallback Ads
- **Location**: `trendtrack_engine.py#L233-L388`, `#L896-L918`, `#L988-L1089`, `#L1176-L1277`.
- **Gaps & Bugs Verified via Dry-Run**:
  1. **Missing Niche Keywords (`infer_store_niche`, `#L906-L918`)**: Rules lack `"apothecary"`, `"herbal"`, `"remedies"`, `"medicinal"`, `"foraging"`, `"homestead"`. Dry-run of `infer_store_niche("The Forgotten Apothecary", "Natural herbal remedies apothecary book", [], "forgottenapothecarybook.com")` returned `"Direct-to-Consumer (DTC)"`.
  2. **Empty Herbal Benchmark & Similar Shops (`KNOWN_STORE_PROFILES` `#L233`, `SIMILAR_SHOPS_DIRECTORY` `#L1176`)**: Zero herbal/apothecary domains exist in either dictionary. `get_similar_shops_for_domain("forgottenapothecarybook.com", ...)` returns wall-chart and electronics stores (`biblehistorychart.com`, `adamschart.org`, ..., `nillkin.com`) instead of `forgottenhomeapothecary.com` / `thelostbookofremedies.org` / `foragersguide.com`.
  3. **Fabricated Active Google Ads When `gads_live_count == 0` (`compute_trendtrack_pro_metrics`, `#L1078-L1081`)**: Even if live Google Ads Transparency returns `gads_live_count = 0`, line `#L1078` executes `google_active = gads_live_count if gads_live_count > 0 else max(6, int(round(monthly_visits / 3200.0)))`, fabricating `33` active Google Ads (`89` total) and `$23.3K/mo` Google Ad spend when `kw_vol = 18,000` (`monthly_visits = 105,600`, `$154.7K/mo` est. revenue).
  4. **Unordered Domain Lookup (`server.py#L433-L436`)**: `SELECT * FROM candidates WHERE lower(competitor_domain) LIKE ? LIMIT 1` has no `ORDER BY` and uses `%dom%` substring matching; while `forgottenapothecarybook.com` does not substring-match `forgottenhomeapothecary.com`, any duplicate domain rows return arbitrary order.

### Bug 6 — `adams_hunter.py` & `harvester.py`: Missing `KNOWN_PRODUCT_FORM_MAP` Entry Risk
- **Location**: `adams_hunter.py#L105-L181`, `harvester.py#L129-L251`.
- **Mechanism**: Because `forgottenapothecarybook.com` is not in `KNOWN_PRODUCT_FORM_MAP`, automated ingestion (`upsert_candidate` / `live-hunt` / `extension-ingest`) relies on `classify_product_form(title, html, shopify_prods)`. If the site uses a non-Shopify funnel (e.g., ClickBank/Funnelish/JS checkout) where `"printed book"`, `"mailed to your door"`, or `"s&h"` aren't in the first 120KB of static HTML and `/products.json` returns 404, `classify_product_form` falls through to `digital_only_pdf` (`$0` COGS) instead of `hybrid_physical_dominant` (`~$5.8` COGS).
