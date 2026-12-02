# -*- coding: utf-8 -*-
"""Google Keyword Planner CSV parser (Volume >= 1,000/mo) and High-Ticket (>= $30) Google Sheet lead filter."""

import csv
import io
import json
import re
import urllib.parse
from pathlib import Path


MARKETPLACE_NOISE_DOMAINS = (
    "themeforest.net",
    "codecanyon.net",
    "videohive.net",
    "audiojungle.net",
    "cgtrader.com",
    "creativemarket.com",
    "designbundles.net",
    "webflow.com",
    "framer.com",
    "itch.io",
    "notion.com",
    "etsy.com",
    "teacherspayteachers.com",
    "gumroad.com",
    "payhip.com",
)


def parse_gkp_csv_bytes(raw_bytes: bytes, min_volume: int = 1000) -> list[dict]:
    text = ""
    for enc in ("utf-16", "utf-8-sig", "utf-8", "latin-1"):
        try:
            text = raw_bytes.decode(enc)
            if "Keyword" in text or "Từ khóa" in text or "Searches" in text or "\t" in text or "," in text:
                break
        except Exception:
            continue

    lines = [ln for ln in text.splitlines() if ln.strip()]
    header_idx = 0
    for idx, ln in enumerate(lines[:10]):
        low = ln.lower()
        if ("keyword" in low or "từ khóa" in low) and ("searches" in low or "tìm kiếm" in low or "volume" in low):
            header_idx = idx
            break

    body = "\n".join(lines[header_idx:])
    delim = "\t" if "\t" in lines[header_idx] else ","
    reader = csv.DictReader(io.StringIO(body), delimiter=delim)

    extracted = []
    for row in reader:
        norm = {(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
        kw = norm.get("keyword") or norm.get("từ khóa") or ""
        if not kw:
            continue

        vol_str = (
            norm.get("avg. monthly searches")
            or norm.get("số lần tìm kiếm trung bình hàng tháng")
            or norm.get("volume")
            or "0"
        )
        vol_digits = re.sub(r"[^\d]", "", vol_str)
        vol = int(vol_digits) if vol_digits else 0
        if vol < min_volume:
            continue

        cpc_low_str = (
            norm.get("top of page bid (low range)")
            or norm.get("giá thầu đầu trang (phạm vi thấp)")
            or norm.get("cpc")
            or "0"
        )
        cpc_high_str = (
            norm.get("top of page bid (high range)")
            or norm.get("giá thầu đầu trang (phạm vi cao)")
            or cpc_low_str
        )
        currency = norm.get("currency") or norm.get("đơn vị tiền tệ") or "USD"

        def _parse_money(s: str) -> float:
            cleaned = re.sub(r"[^\d.,]", "", s).replace(",", ".")
            try:
                val = float(cleaned)
                if currency.upper() == "VND" or val > 500:
                    val = round(val / 25400.0, 2)
                return round(val, 2)
            except ValueError:
                return 0.0

        c_low = _parse_money(cpc_low_str)
        c_high = _parse_money(cpc_high_str)
        avg_cpc = round((c_low + c_high) / 2, 2) if (c_low and c_high) else (c_low or c_high or 1.20)

        extracted.append({
            "keyword": kw.lower(),
            "volume": vol,
            "cpc": avg_cpc,
            "market": "US",
        })
    return extracted


def extract_high_ticket_sheet_domains(json_path: Path, min_price: float = 30.0) -> list[tuple[str, str, str]]:
    """Extract only standalone DTC domains from user's Google Sheet whose observed price is >= $30 (drops cheap $3-$19 items)."""
    if not json_path.exists():
        return []
    raw = json.loads(json_path.read_text(encoding="utf-8"))
    out = []
    seen = set()

    for row in raw.get("Sản phẩm PDF", [])[1:]:
        price_raw = row.get("F", "")
        url = row.get("G", "")
        seller = row.get("C", "")
        niche = row.get("A", "Sản phẩm PDF")
        if not url:
            continue
        dom = urllib.parse.urlparse(url).netloc.lower().removeprefix("www.")
        if not dom or any(n in dom for n in MARKETPLACE_NOISE_DOMAINS) or dom in seen:
            continue
        nums = [float(x) for x in re.findall(r"\d+(?:\.\d+)?", price_raw)]
        if nums and max(nums) < min_price:
            continue
        seen.add(dom)
        out.append((dom, seller or dom, niche))

    for row in raw.get("Đầu bếp", [])[1:]:
        creator = row.get("A", "")
        url = row.get("B", "")
        if not url:
            continue
        dom = urllib.parse.urlparse(url).netloc.lower().removeprefix("www.")
        if not dom or any(x in dom for x in ("linktr.ee", "patreon", "books.google", "penguin", "payhip", "substack")) or dom in seen:
            continue
        seen.add(dom)
        out.append((dom, creator.split("—")[-1].strip(), "Sách Nấu Ăn & Meal Prep Số"))

    return out
