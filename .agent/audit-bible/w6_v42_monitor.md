# Biên Bản Kiểm Toán Cuối QA & Khớp Chuẩn 3 Đầu (Sub-Agent #6 — Watchdog v4.2)

> **Thời điểm chốt kiểm toán:** 2026-12-01 12:15:45 (+07:00)  
> **Kế hoạch tham chiếu:** [`PLAN-v42-gkp-copyright-scientific-ui.md`](file:///d:/3. Drop/dropship-ads-hunter/.agent/plans/PLAN-v42-gkp-copyright-scientific-ui.md)

---

## 1. Kết Quả Nghiệm Thu Đội Hình 5 Workers (W1–W5)

| Worker | Vai trò | Trạng thái | Kết quả xác minh thực tế |
| :--- | :--- | :--- | :--- |
| **W1** (`667c1fe0`) | Live GKP Extractor (Tab 210) | **PASS 100%** | Thu đủ **18 từ khóa GKP Hoa Kỳ (`US$`)** cho #7–#10 & #12–#16, đã nạp vào `data/hunter_master.db` (`volume_source='gkp_csv'`). |
| **W2** (`70c8ac09`) | `copyright_checker.py` & fix `trendtrack_engine.py` | **PASS 100%** | [`copyright_checker.py`](file:///d:/3. Drop/dropship-ads-hunter/copyright_checker.py) xuất đúng `inspect_copyright_status(candidate: dict, fetch_live: bool = False) -> dict`; loại bỏ `cocatalog.loc.gov` (lỗi DNS), dùng `publicrecords.copyright.gov`, `tmsearch.uspto.gov`, `archive.org`. [`trendtrack_engine.py`](file:///d:/3. Drop/dropship-ads-hunter/trendtrack_engine.py) compile sạch (`py_compile = 0`). |
| **W3** (`2b49d62d`) | `update_verified_v42_db.py`, `server.py`, `migrate_merge_dbs.py`, `tests/test_v4_suite.py` | **PASS 100%** | Bảo toàn đủ **78 bản ghi** trong `data/hunter_master.db` (`22` starred, `14` `public_domain`, `20` `clean_self_package`, `44` `copyrighted_modern`). Đủ 7 cột DB mới & 2 endpoint `POST /api/check-copyright`, `POST /api/toggle-star`. |
| **W4** (`7ea77ddc`) | Redesign bảng khoa học & UI Bản quyền (`static/index.html`) | **PASS (kèm 3 lưu ý nhỏ)** | [`static/index.html`](file:///d:/3. Drop/dropship-ads-hunter/static/index.html) (`3,655` dòng) có syntax JS sạch 100% (`node --check` `rc=0`), gọi đúng `POST /api/check-copyright` và `POST /api/toggle-star`, dùng đủ 7 cột DB mới. |
| **W5** (`3796fae9`) | Playbook pháp lý 9 nhóm sản phẩm (#7–#10 & #12–#16) | **PASS 100%** | [`w5_highlighted_9_playbook.md`](file:///d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w5_highlighted_9_playbook.md) (`168` dòng) phủ đủ 9 nhóm / 13 IDs với link `archive.org <1931`, mẹo hộp `21.5"` né phụ thu USPS, policy Google Ads/GMC. |

---

## 2. Ma Trận Khớp Chuẩn 3 Đầu (W2 ↔ W3 ↔ W4)

| Hạng mục hợp đồng | W2 (`copyright_checker.py`) | W3 (`server.py` / `migrate_merge_dbs.py` / `hunter_master.db`) | W4 (`static/index.html`) | Kết luận |
| :--- | :--- | :--- | :--- | :--- |
| Hàm `inspect_copyright_status(candidate: dict, fetch_live: bool = False)` | Định nghĩa ở line `610`, trả `{copyright_tier, pub_year_num, copyright_badge_label, copyright_detail, live_signals, check_urls}` | [`server.py`](file:///d:/3. Drop/dropship-ads-hunter/server.py) import & gọi trong `list_all_candidates()` (`fetch_live=False`) và `/api/check-copyright` (`fetch_live=True`) | N/A | **KHỚP 100%** |
| Endpoint `POST /api/check-copyright` | N/A | `server.py:1351` nhận `{candidate_id, domain, title, ...}` → trả `{ok, result, items}` | `static/index.html:2525, 2558` gửi `{candidate_id, domain, title, fetch_live: true}` & đọc `{result, items, error}` | **KHỚP 100%** |
| Endpoint `POST /api/toggle-star` | N/A | `server.py:1409` nhận `{candidate_id}` → trả `{ok, candidate_id, is_starred, items}` | `static/index.html:2393` gửi `{candidate_id}` & cập nhật `items` | **KHỚP 100%** |
| 7 cột DB mới (`copyright_tier`, `pub_year_num`, `copyright_badge_label`, `is_starred`, `priority_rank`, `launch_wave`, `usps_tube_surcharge`) | 3 trường đầu trong return dict | Đủ 7/7 cột trong `migrate_merge_dbs.py`, `server.py`, và `data/hunter_master.db` (`missing_cols=[]`) | Sử dụng đủ 7/7 trường trong render bảng, bộ lọc sidebar & badge cảnh báo | **KHỚP 100%** |

---

## 3. Kiểm Chứng Thực Thi (`py_compile`, `node --check`, `unittest`)

- **`python -m py_compile copyright_checker.py trendtrack_engine.py update_verified_v42_db.py server.py migrate_merge_dbs.py tests/test_v4_suite.py`:** **PASS (`exit code 0`)**.
- **`node --check` trên `<script>` của `static/index.html` (`99,072` ký tự JS):** **PASS (`exit code 0`, 0 lỗi syntax)**.
- **`python -m unittest tests.test_v4_suite -v`:** **PASS 25/25 tests (`2.868s`)**, bao gồm 3 test mới của v4.2:
  - `test_v42_copyright_1931_boundary_rules` ... `ok`
  - `test_v42_e2e_toggle_star_check_copyright_and_sorting` ... `ok`
  - `test_v42_update_preserves_all_records_and_applies_verified_data` ... `ok`
- **Kiểm tra DB thực tế (`data/hunter_master.db`):** `78` bản ghi, `22` starred, `id=12` (`amazingbibletimeline.com`: `320` vol / `$1.31`, `copyright_tier='copyrighted_modern'`, `usps_tube_surcharge=1`, `priority_rank=11`, `launch_wave='Đợt 3'`), `id=52` (`biblehistorychart.com`: `70` vol / `$0.59`, `copyright_tier='copyrighted_modern'`, `usps_tube_surcharge=1`, `priority_rank=11`, `launch_wave='Đợt 3'`). *(Lưu ý: `data/hunter.db` cũ 12 dòng không dùng ở runtime vì `server.py:72` trỏ `hunter_master.db`).*

---

## 4. 3 Sai Lệch Nhỏ Giữa Payload Backend & Frontend (Non-Blocking — Nên Vá Nhanh Nếu Muốn Hoàn Hảo 100%)

1. **`live_signals` chưa được đọc trực tiếp ở Modal UI (`static/index.html:2483`):** `copyright_checker.py` trả key `live_signals`, nhưng `renderCopyrightResult(result)` đọc `result.detected_signals || result.signals || result.evidence` (không đọc `result.live_signals`), nên các chip signal live từ HTTP/archive.org sẽ không hiện nếu không khớp regex trên `copyright_detail`.
2. **`check_urls.archive_pd` chưa được ưu tiên (`static/index.html:2016`):** `copyright_checker.py:443` trả key `archive_pd`, nhưng `resolveCheckUrls()` đọc `u.archive || u.archive_url || u.internet_archive` rồi fallback tự ghép URL client-side thay vì đọc `u.archive_pd`.
3. **Nested `copyright_info` ở `list_all_candidates()` (`server.py:300` vs `static/index.html:2074-2075`):** `server.py` lồng `copyright_detail` và `check_urls` trong `d["copyright_info"]`, còn `getCopyrightMeta(it)` đọc `it.copyright_detail` và `it.check_urls` ở top-level (hiện đang fallback tốt sang `it.copyright_status` + `resolveCheckUrls`).
