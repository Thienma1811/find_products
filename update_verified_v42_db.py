# -*- coding: utf-8 -*-
"""
Verified v4.2 Database Updater (`update_verified_v42_db.py`).

Safely applies:
1. Schema extensions (`copyright_tier`, `pub_year_num`, `copyright_badge_label`,
   `is_starred`, `priority_rank`, `launch_wave`, `usps_tube_surcharge`) via idempotent ALTER TABLE.
2. Verified live data for `id=12` (amazingbibletimeline.com) and `id=52` (biblehistorychart.com),
   correcting copyright status (2023 / 2026), USPS >30" tube surcharge, real GKP volumes/CPCs,
   and Meta/Google Ads counts.
3. Live US Google Keyword Planner metrics (Worker 1 Browser audit 11/2025–10/2026) for the
   9 highlighted groups (#7–#10 & #12–#16).
4. Priority rankings (`1..16`), launch waves (`Đợt 1/2/3`), and `is_starred = 1` highlights.
5. Full <1931 US Copyright Law classification across all 78 records via `inspect_copyright_status`.

Zero-loss invariant: NEVER deletes candidates; verifies `after_ids == before_ids` before commit.
"""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any

from ai_brain import build_baseline_analysis
from copyright_checker import inspect_copyright_status

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = BASE_DIR / "data" / "hunter_master.db"

V42_ALTER_SPECS: list[tuple[str, str]] = [
    ("copyright_tier", "TEXT DEFAULT 'clean_self_package'"),
    ("pub_year_num", "INTEGER DEFAULT 0"),
    ("copyright_badge_label", "TEXT DEFAULT 'Tự đóng gói · Sạch'"),
    ("is_starred", "INTEGER DEFAULT 0"),
    ("priority_rank", "INTEGER DEFAULT 99"),
    ("launch_wave", "TEXT DEFAULT 'Đợt 3'"),
    ("usps_tube_surcharge", "INTEGER DEFAULT 0"),
]

# Rank -> (launch_wave, all_candidate_ids, starred_candidate_ids)
PRIORITY_SPECS: dict[int, tuple[str, tuple[int, ...], set[int]]] = {
    1: ("Đợt 1", (1, 53), {1}),
    2: ("Đợt 1", (2, 14), {2, 14}),
    3: ("Đợt 1", (8, 59), {8, 59}),
    4: ("Đợt 1", (3, 18, 45, 60), {3, 18, 45, 60}),
    5: ("Đợt 2", (19,), set()),
    6: ("Đợt 2", (4, 65, 66), set()),
    7: ("Đợt 2", (9,), {9}),
    8: ("Đợt 2", (43,), {43}),
    9: ("Đợt 2", (44, 58), {44, 58}),
    10: ("Đợt 2", (24, 28), {24, 28}),
    11: ("Đợt 3", (12, 52), set()),
    12: ("Đợt 3", (5, 36), {5, 36}),
    13: ("Đợt 3", (56,), {56}),
    14: ("Đợt 3", (6, 54), {6, 54}),
    15: ("Đợt 3", (10,), {10}),
    16: ("Đợt 3", (55,), {55}),
}

# Only posters whose shortest side > 30" (e.g. 37x45 / 45x37) cannot avoid USPS >30" tube surcharge (+$10)
TUBE_SURCHARGE_IDS: set[int] = {12, 52}

# Verified candidate-level metadata updates for audited Bible Timeline competitors
VERIFIED_CANDIDATE_OVERRIDES: dict[int, dict[str, Any]] = {
    12: {
        "total_volume": 320,
        "avg_cpc": 1.31,
        "volume_source": "gkp_csv",
        "fb_ads_status": "1 Fanpage (Amazing Bible History: Timeline, Facts, Q&A) · 13 Ads Active (8 Video, 5 Ảnh)",
        "google_search_ads": "13 mẫu Live (LuckyBert LLC · Bền 1,213 ngày)",
        "est_monthly_revenue": "$25,000 – $40,000/th (Google Ads ~$3k-$4k + 1,117 blog SEO)",
        "copyright_tier": "copyrighted_modern",
        "pub_year_num": 2023,
        "pub_year": "McFate 1931 · Tái bản Copyright 2023",
        "copyright_badge_label": "Có Bản Quyền (2023)",
        "copyright_status": "Có Bản Quyền (McFate 13/06/1931 + Copyright 2023 ISBN 978-0-9761321-2-3)",
        "usps_tube_surcharge": 1,
        "priority_rank": 11,
        "launch_wave": "Đợt 3",
        "adams_similarity_score": 70,
        "win_score": 70,
        "copyright_and_risk_note": (
            "KHÔNG PHẢI PUBLIC DOMAIN <1931. Bản gốc vòng tròn của Ammon M. McFate đăng ký 13/06/1931 "
            "(USCO Class I, No. 4448); bản đang bán ghi Copyright 2023 (ISBN 978-0-9761321-2-3), cập nhật tới 2024. "
            "Khổ cuộn ống 37×45\" bị phụ thu USPS +$10/đơn (>30\"). Không clone file; nếu đánh ngách này chỉ dùng "
            "dữ liệu niên biểu Ussher (1650) tự vẽ layout mới hoặc dùng bản Adams 1871 PD."
        ),
    },
    52: {
        "total_volume": 70,
        "avg_cpc": 0.59,
        "volume_source": "gkp_csv",
        "fb_ads_status": "0 Ads Active (Đã check Domain, bibletimelinechart.com, Brand)",
        "google_search_ads": "0 mẫu Live (Bỏ trống Search · Đã gắn tag AW-18552540620)",
        "est_monthly_revenue": "$6,400 – $20,000/th (Amazon B0BMWW7WWP 176 rev + SEO)",
        "copyright_tier": "copyrighted_modern",
        "pub_year_num": 2026,
        "pub_year": "© 2026 Really Amazing (USCO 1-11899647391)",
        "copyright_badge_label": "Có Bản Quyền (2026)",
        "copyright_status": "Có Bản Quyền (© 2026 Really Amazing · USCO 1-11899647391)",
        "usps_tube_surcharge": 1,
        "priority_rank": 11,
        "launch_wave": "Đợt 3",
        "adams_similarity_score": 68,
        "win_score": 68,
        "copyright_and_risk_note": (
            "KHÔNG PHẢI PUBLIC DOMAIN <1931. Store Shopify thebibletimeline.myshopify.com của Really Amazing / "
            "The Nexan ghi © 2026 và nộp USCO Service Request #: 1-11899647391 (37 CFR §202.3), thêm icon vector, "
            "QR 208 điểm và sự kiện tới 2021+. Khổ cuộn ống 45×37\" chịu phụ thu USPS +$10/đơn (>30\")."
        ),
    },
}

# Verified live US Google Keyword Planner data (Nov 2025 – Oct 2026)
VERIFIED_GKP_KEYWORDS: dict[int, dict[str, Any]] = {
    12: {
        "total_volume": 320,
        "avg_cpc": 1.31,
        "keywords": [
            ("bible timeline", "GKP Thật US (Cụm rộng)", 9900, 1.18, "US"),
            ("bible timeline chart", "GKP Thật US (Cụm chung)", 4400, 0.50, "US"),
            ("amazing bible timeline", "GKP Thật US (Brand)", 320, 1.32, "US"),
            ("amazing bible timeline chart", "GKP Thật US (Brand)", 210, 1.27, "US"),
        ],
    },
    52: {
        "total_volume": 70,
        "avg_cpc": 0.59,
        "keywords": [
            ("bible history timeline", "GKP Thật US (Ngách)", 1000, 0.65, "US"),
            ("bible history timeline chart", "GKP Thật US (Ngách)", 170, 0.50, "US"),
            ("bible history chart", "GKP Thật US (Brand/Ngách)", 70, 0.59, "US"),
            ("bible timeline wall chart", "GKP Thật US (Ngách)", 30, 0.42, "US"),
        ],
    },
    9: {
        "total_volume": 9700,
        "avg_cpc": 1.94,
        "keywords": [
            ("the kybalion book", "GKP Thật US ($0.29–$5.50)", 8100, 2.90, "US"),
            ("the art of worldly wisdom", "GKP Thật US ($0.24–$1.71)", 1600, 0.98, "US"),
        ],
    },
    43: {
        "total_volume": 210,
        "avg_cpc": 1.74,
        "keywords": [
            ("brain training for dogs", "GKP Thật US ($0.65–$2.82)", 210, 1.74, "US"),
        ],
    },
    44: {
        "total_volume": 5880,
        "avg_cpc": 2.21,
        "keywords": [
            ("mcguffey readers", "GKP Thật US ($0.14–$0.50 · +50% YoY)", 5400, 0.32, "US"),
            ("phonics reading program", "GKP Thật US ($1.88–$6.30)", 480, 4.09, "US"),
        ],
    },
    58: {
        "total_volume": 480,
        "avg_cpc": 4.09,
        "keywords": [
            ("phonics reading program", "GKP Thật US ($1.88–$6.30)", 480, 4.09, "US"),
        ],
    },
    28: {
        "total_volume": 800,
        "avg_cpc": 5.22,
        "keywords": [
            ("daniel and the revelation", "GKP Thật US ($0.38–$10.06)", 480, 5.22, "US"),
            ("uriah smith", "GKP Thật US (Low)", 320, 0.0, "US"),
        ],
    },
    5: {
        "total_volume": 150,
        "avg_cpc": 0.38,
        "keywords": [
            ("culpepers complete herbal", "GKP Thật US ($0.21–$0.54)", 140, 0.38, "US"),
            ("edible wild plants chart", "GKP Thật US", 10, 0.0, "US"),
        ],
    },
    56: {
        "total_volume": 400,
        "avg_cpc": 0.60,
        "keywords": [
            ("circle of fifths poster", "GKP Thật US ($0.35–$0.85)", 390, 0.60, "US"),
            ("guitar music theory chart", "GKP Thật US", 10, 0.0, "US"),
        ],
    },
    6: {
        "total_volume": 590,
        "avg_cpc": 1.23,
        "keywords": [
            ("acupuncture meridian chart", "GKP Thật US ($0.45–$2.01)", 590, 1.23, "US"),
        ],
    },
    54: {
        "total_volume": 10,
        "avg_cpc": 0.0,
        "keywords": [
            ("human anatomy wall chart", "GKP Thật US (Medium)", 10, 0.0, "US"),
        ],
    },
    10: {
        "total_volume": 1310,
        "avg_cpc": 0.41,
        "keywords": [
            ("escoffier cookbook", "GKP Thật US ($0.15–$0.64)", 720, 0.40, "US"),
            ("le guide culinaire", "GKP Thật US ($0.22–$0.60)", 590, 0.41, "US"),
        ],
    },
    55: {
        "total_volume": 100,
        "avg_cpc": 0.97,
        "keywords": [
            ("periodic table wall chart", "GKP Thật US ($0.26–$1.67)", 90, 0.97, "US"),
            ("illustrated periodic table poster", "GKP Thật US (Medium)", 10, 0.0, "US"),
        ],
    },
}


def _ensure_v42_columns(conn: sqlite3.Connection) -> list[str]:
    existing_cols = {r[1] for r in conn.execute("PRAGMA table_info(candidates)").fetchall()}
    added_cols: list[str] = []
    for col_name, col_def in V42_ALTER_SPECS:
        if col_name not in existing_cols:
            conn.execute(f"ALTER TABLE candidates ADD COLUMN {col_name} {col_def}")
            added_cols.append(col_name)
    return added_cols


def _build_priority_lookup() -> dict[int, tuple[int, str, int]]:
    lookup: dict[int, tuple[int, str, int]] = {}
    for rank, (wave, all_ids, starred_ids) in PRIORITY_SPECS.items():
        for cid in all_ids:
            lookup[cid] = (rank, wave, 1 if cid in starred_ids else 0)
    return lookup


def apply_v42_updates(db_path: Path = DEFAULT_DB_PATH) -> dict[str, Any]:
    """Safely migrate schema and apply verified v4.2 updates without deleting any candidate."""
    if not db_path.exists():
        raise FileNotFoundError(f"Missing target database: {db_path}")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        before_ids = {r["id"] for r in conn.execute("SELECT id FROM candidates").fetchall()}
        before_count = len(before_ids)
        if before_count == 0:
            raise RuntimeError("Target candidates table is empty; aborting update.")

        added_cols = _ensure_v42_columns(conn)
        priority_lookup = _build_priority_lookup()

        # 1. Apply verified competitor audit overrides (id=12, id=52)
        for cid, ov in VERIFIED_CANDIDATE_OVERRIDES.items():
            if cid not in before_ids:
                continue
            row = conn.execute("SELECT analysis_json FROM candidates WHERE id = ?", (cid,)).fetchone()
            analysis_obj = {}
            try:
                analysis_obj = json.loads((row["analysis_json"] if row else "") or "{}")
            except Exception:
                analysis_obj = {}
            if isinstance(analysis_obj, dict) and ov.get("copyright_and_risk_note"):
                analysis_obj["copyright_and_risk"] = ov["copyright_and_risk_note"]
            conn.execute(
                """
                UPDATE candidates
                SET total_volume = ?,
                    avg_cpc = ?,
                    volume_source = ?,
                    fb_ads_status = ?,
                    google_search_ads = ?,
                    est_monthly_revenue = ?,
                    copyright_tier = ?,
                    pub_year_num = ?,
                    pub_year = ?,
                    copyright_badge_label = ?,
                    copyright_status = ?,
                    usps_tube_surcharge = ?,
                    priority_rank = ?,
                    launch_wave = ?,
                    adams_similarity_score = ?,
                    win_score = ?,
                    analysis_json = ?
                WHERE id = ?
                """,
                (
                    ov["total_volume"],
                    ov["avg_cpc"],
                    ov["volume_source"],
                    ov["fb_ads_status"],
                    ov["google_search_ads"],
                    ov["est_monthly_revenue"],
                    ov["copyright_tier"],
                    ov["pub_year_num"],
                    ov["pub_year"],
                    ov["copyright_badge_label"],
                    ov["copyright_status"],
                    ov["usps_tube_surcharge"],
                    ov["priority_rank"],
                    ov["launch_wave"],
                    ov["adams_similarity_score"],
                    ov["win_score"],
                    json.dumps(analysis_obj, ensure_ascii=False),
                    cid,
                ),
            )

        # 2. Apply verified live US GKP keywords & volumes for id=12, 52, and the 9 highlighted groups
        gkp_updated = 0
        for cid, gkp_spec in VERIFIED_GKP_KEYWORDS.items():
            if cid not in before_ids:
                continue
            conn.execute("DELETE FROM keywords WHERE candidate_id = ?", (cid,))
            for kw_text, kw_type, vol, cpc, market in gkp_spec["keywords"]:
                conn.execute(
                    "INSERT INTO keywords (candidate_id, keyword, kw_type, volume, cpc, market) VALUES (?, ?, ?, ?, ?, ?)",
                    (cid, kw_text, kw_type, int(vol), float(cpc), market),
                )
            conn.execute(
                "UPDATE candidates SET total_volume = ?, avg_cpc = ?, volume_source = 'gkp_csv' WHERE id = ?",
                (int(gkp_spec["total_volume"]), float(gkp_spec["avg_cpc"]), cid),
            )
            gkp_updated += 1

        # 3. Classify all rows: copyright_tier, pub_year_num, copyright_badge_label, priority_rank, launch_wave, is_starred, usps_tube_surcharge
        # Also refresh analysis_json for rows whose GKP/score metrics were updated so Drawer Tab 1 reflects exact v4.2 numbers
        tier_counts: dict[str, int] = {}
        starred_count = 0
        updated_ids_set = set(VERIFIED_CANDIDATE_OVERRIDES.keys()) | set(VERIFIED_GKP_KEYWORDS.keys())
        rows = conn.execute("SELECT * FROM candidates ORDER BY id").fetchall()
        for r in rows:
            d = dict(r)
            cid = int(d["id"])
            cp_info = inspect_copyright_status(d, fetch_live=False)

            if cid in VERIFIED_CANDIDATE_OVERRIDES:
                ov = VERIFIED_CANDIDATE_OVERRIDES[cid]
                c_tier = ov["copyright_tier"]
                p_year = ov["pub_year_num"]
                c_badge = ov["copyright_badge_label"]
            else:
                c_tier = cp_info["copyright_tier"]
                p_year = int(d.get("pub_year_num") or cp_info["pub_year_num"] or 0)
                c_badge = cp_info["copyright_badge_label"]

            rank, wave, starred = priority_lookup.get(cid, (99, "Đợt 3", 0))
            tube_surcharge = 1 if cid in TUBE_SURCHARGE_IDS else 0

            new_analysis_json = d.get("analysis_json") or "{}"
            if cid in updated_ids_set:
                refreshed = build_baseline_analysis(d)
                if cid in VERIFIED_CANDIDATE_OVERRIDES and VERIFIED_CANDIDATE_OVERRIDES[cid].get("copyright_and_risk_note"):
                    refreshed["copyright_and_risk"] = VERIFIED_CANDIDATE_OVERRIDES[cid]["copyright_and_risk_note"]
                new_analysis_json = json.dumps(refreshed, ensure_ascii=False)

            conn.execute(
                """
                UPDATE candidates
                SET copyright_tier = ?,
                    pub_year_num = ?,
                    copyright_badge_label = ?,
                    priority_rank = ?,
                    launch_wave = ?,
                    is_starred = ?,
                    usps_tube_surcharge = ?,
                    analysis_json = ?
                WHERE id = ?
                """,
                (c_tier, p_year, c_badge, rank, wave, starred, tube_surcharge, new_analysis_json, cid),
            )
            tier_counts[c_tier] = tier_counts.get(c_tier, 0) + 1
            starred_count += starred

        after_ids = {r["id"] for r in conn.execute("SELECT id FROM candidates").fetchall()}
        after_count = len(after_ids)
        if after_count != before_count or after_ids != before_ids:
            conn.rollback()
            raise RuntimeError(
                f"Zero-loss check FAILED: before={before_count}, after={after_count}. Rolled back!"
            )

        conn.commit()
        return {
            "ok": True,
            "db_path": str(db_path),
            "before_count": before_count,
            "after_count": after_count,
            "added_columns": added_cols,
            "gkp_updated_candidates": gkp_updated,
            "starred_count": starred_count,
            "copyright_tier_counts": tier_counts,
        }
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    summary = apply_v42_updates(DEFAULT_DB_PATH)
    print("V42_UPDATE_COMPLETE:", json.dumps(summary, ensure_ascii=False))
