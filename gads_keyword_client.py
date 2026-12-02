# -*- coding: utf-8 -*-
"""Google Ads Keyword Planner Official REST API Client (OAuth2), gkp_inbox Folder Sync, and Transparent Revenue Estimator."""

import json
import urllib.parse
import urllib.request
from pathlib import Path

from gkp_parser import parse_gkp_csv_bytes


def parse_gads_historical_metrics_payload(api_json: dict, min_volume: int = 1000) -> list[dict]:
    """Parse Google Ads API generateKeywordHistoricalMetrics response and filter >= min_volume."""
    results = api_json.get("results") or []
    out = []
    for item in results:
        kw_text = (item.get("text") or "").strip().lower()
        if not kw_text:
            continue
        metrics = item.get("keywordMetrics") or {}
        vol = int(metrics.get("avgMonthlySearches") or 0)
        if vol < min_volume:
            continue
        low_micros = int(metrics.get("lowTopOfPageBidMicros") or 0)
        high_micros = int(metrics.get("highTopOfPageBidMicros") or 0)
        cpc_low = round(low_micros / 1_000_000.0, 2) if low_micros else 0.0
        cpc_high = round(high_micros / 1_000_000.0, 2) if high_micros else cpc_low
        avg_cpc = round((cpc_low + cpc_high) / 2.0, 2) if (cpc_low and cpc_high) else (cpc_low or cpc_high or 1.25)
        out.append({
            "keyword": kw_text,
            "volume": vol,
            "cpc": avg_cpc,
            "cpc_low": cpc_low,
            "cpc_high": cpc_high,
            "competition": metrics.get("competition", "UNSPECIFIED"),
            "market": "US",
            "volume_source": "gads_api",
        })
    return out


def _exchange_refresh_token(client_id: str, client_secret: str, refresh_token: str) -> str:
    body = urllib.parse.urlencode({
        "client_id": client_id.strip(),
        "client_secret": client_secret.strip(),
        "refresh_token": refresh_token.strip(),
        "grant_type": "refresh_token",
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://oauth2.googleapis.com/token",
        data=body,
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )
    with urllib.request.urlopen(req, timeout=12) as resp:
        data = json.loads(resp.read().decode("utf-8", errors="replace"))
    token = data.get("access_token", "")
    if not token:
        raise RuntimeError(f"OAuth2 token exchange failed: {data}")
    return token


def fetch_keyword_metrics_gads_api(
    keywords: list[str],
    config: dict,
    geo_id: str = "2840",
    min_volume: int = 1000,
) -> list[dict]:
    """Query official Google Ads API generateKeywordHistoricalMetrics using OAuth2 + Developer Token."""
    dev_token = (config.get("gads_developer_token") or "").strip()
    customer_id = (config.get("gads_customer_id") or "").replace("-", "").strip()
    login_customer_id = (config.get("gads_login_customer_id") or "").replace("-", "").strip()
    client_id = (config.get("gads_client_id") or "").strip()
    client_secret = (config.get("gads_client_secret") or "").strip()
    refresh_token = (config.get("gads_refresh_token") or "").strip()

    if not all([dev_token, customer_id, client_id, client_secret, refresh_token]):
        raise ValueError(
            "Chưa cấu hình đủ thông số Google Ads API (Developer Token, Customer ID, Client ID, Client Secret, Refresh Token)."
        )

    clean_kws = sorted({k.strip().lower() for k in keywords if k and k.strip()})[:700]
    if not clean_kws:
        return []

    access_token = _exchange_refresh_token(client_id, client_secret, refresh_token)
    url = f"https://googleads.googleapis.com/v18/customers/{customer_id}:generateKeywordHistoricalMetrics"
    payload = {
        "keywords": clean_kws,
        "geoTargetConstants": [f"geoTargetConstants/{geo_id}"],
        "keywordPlanNetwork": "GOOGLE_SEARCH",
        "language": "languageConstants/1000",
    }
    headers = {
        "Authorization": f"Bearer {access_token}",
        "developer-token": dev_token,
        "Content-Type": "application/json",
    }
    if login_customer_id:
        headers["login-customer-id"] = login_customer_id

    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=20) as resp:
        api_json = json.loads(resp.read().decode("utf-8", errors="replace"))
    return parse_gads_historical_metrics_payload(api_json, min_volume=min_volume)


def ensure_gkp_inbox_readme(inbox_dir: Path) -> None:
    inbox_dir.mkdir(parents=True, exist_ok=True)
    readme = inbox_dir / "README_THA_FILE_GKP_VAO_DAY.txt"
    if not readme.exists():
        readme.write_text(
            "HƯỚNG DẪN ĐỒNG BỘ TỪ KHOÁ GOOGLE KEYWORD PLANNER (0đ - AN TOÀN 100% CHO TÀI KHOẢN ĐÃ CHI TIÊU):\n"
            "1. Mở Google Ads Keyword Planner trên trình duyệt Chrome đã đăng nhập sẵn của anh iu.\n"
            "2. Tải file CSV kết quả từ Google Keyword Planner và thả trực tiếp vào thư mục data/gkp_inbox/ này.\n"
            "3. Trên giao diện Tool, bấm 'Đồng bộ thư mục gkp_inbox' (hoặc kéo thả trực tiếp trên web) -> Tool sẽ lọc tự động mọi từ khoá >= 1,000/tháng kèm CPC thật.\n",
            encoding="utf-8",
        )


def sync_gkp_inbox_folder(inbox_dir: Path, min_volume: int = 1000) -> dict:
    """Scan data/gkp_inbox/*.csv and *.tsv and return deduplicated keywords >= min_volume."""
    ensure_gkp_inbox_readme(inbox_dir)
    files = sorted(list(inbox_dir.glob("*.csv")) + list(inbox_dir.glob("*.tsv")))
    all_kws = {}
    for fp in files:
        try:
            parsed = parse_gkp_csv_bytes(fp.read_bytes(), min_volume=min_volume)
            for k in parsed:
                all_kws[k["keyword"]] = k
        except Exception:
            continue
    return {
        "files_scanned": len(files),
        "file_names": [f.name for f in files],
        "keywords": list(all_kws.values()),
    }


def estimate_store_revenue_transparent(
    monthly_visits: int,
    aov: float,
    product_form: str = "hybrid_physical_dominant",
    has_active_ads: bool = True,
) -> dict:
    """Transparent, legal store revenue estimator combining Similarweb traffic, niche CVR bands, AOV, and ad activity."""
    visits = max(int(monthly_visits or 0), 0)
    eff_aov = max(float(aov or 50.0), 20.0)

    if product_form == "physical_chart":
        cvr_low, cvr_high = 0.020, 0.038
    elif product_form == "digital_only_pdf":
        cvr_low, cvr_high = 0.022, 0.042
    elif product_form == "hybrid_physical_dominant":
        cvr_low, cvr_high = 0.018, 0.034
    else:
        cvr_low, cvr_high = 0.015, 0.028

    if has_active_ads:
        cvr_low *= 1.12
        cvr_high *= 1.15

    rev_min = int(round((visits * cvr_low * eff_aov) / 1000.0) * 1000)
    rev_max = int(round((visits * cvr_high * eff_aov) / 1000.0) * 1000)
    if visits > 0 and rev_min < 5000:
        rev_min = int(visits * cvr_low * eff_aov)
        rev_max = int(visits * cvr_high * eff_aov)

    return {
        "monthly_visits": visits,
        "aov": eff_aov,
        "cvr_range": f"{cvr_low * 100:.1f}% – {cvr_high * 100:.1f}%",
        "rev_min": rev_min,
        "rev_max": max(rev_max, rev_min + 1000 if visits > 0 else 0),
        "formatted": f"${rev_min:,} – ${max(rev_max, rev_min):,}/th (Similarweb {visits:,} visits)",
    }
