# -*- coding: utf-8 -*-
"""Automated test suite for Dropship Google Ads Winner Hunter v4.0 (Tasks 1-5 & 5 Review Focus locks)."""

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

import adams_hunter
import ai_brain
import gads_keyword_client
import harvester
import migrate_merge_dbs
import trendtrack_engine


class TestV4Suite(unittest.TestCase):
    # --- Review Focus #1 & Task 2: 4-tier Product Form Classifier ---
    def test_physical_with_pdf_bonus_classified_as_hybrid(self):
        html = """
        <html><head><title>The Forgotten Home Apothecary Book</title></head>
        <body>
          <h1>Get Your Physical Printed Book Today for $37 + $9.90 S&H (Shipping & Handling)</h1>
          <p>Mailed to your door! Plus receive 2 Free Digital PDF Bonus Guides via instant download.</p>
        </body></html>
        """
        res = harvester.classify_product_form("The Forgotten Home Apothecary", html, [])
        self.assertEqual(res["product_form"], "hybrid_physical_dominant")
        self.assertGreater(res["unit_cost_est"], 0.0)
        self.assertIn("Vật lý", res["format_label"])

    def test_foldout_wall_chart_classified_as_physical_chart(self):
        html = """
        <html><body>
          <h1>Amazing Bible Timeline 37x45 Laminated Wall Chart</h1>
          <p>Giant fold-out timeline poster covering 6,000 years of world history.</p>
        </body></html>
        """
        res = harvester.classify_product_form("Amazing Bible Timeline Wall Chart", html, [])
        self.assertEqual(res["product_form"], "physical_chart")
        self.assertEqual(res["format_type"], "chart")
        self.assertGreater(res["unit_cost_est"], 0.0)

    def test_pure_digital_ebook_classified_as_digital_only(self):
        html = """
        <html><body>
          <h1>Stealth Health Slow Cooker Macro Ebook Bundle</h1>
          <p>100% Instant PDF Download. Digital Cookbook sent straight to your inbox.</p>
        </body></html>
        """
        shopify_prods = [{"title": "Macro Ebook", "variants": [{"price": "59.99", "requires_shipping": False}]}]
        res = harvester.classify_product_form("Stealth Health Macro Ebook", html, shopify_prods)
        self.assertEqual(res["product_form"], "digital_only_pdf")
        self.assertEqual(res["unit_cost_est"], 0.0)

    # --- Review Focus #5 & Task 2: Sheet Extractor filters marketplaces & duplicates ---
    def test_sheet_extractor_filters_marketplaces_and_duplicates(self):
        sample_sheet = {
            "Sản phẩm PDF": [
                {"A": "Header"},
                {"A": "Tâm lý", "B": "CBT", "C": "Gumroad Seller", "D": "Cheap PDF", "F": "45 USD", "G": "https://someone.gumroad.com/l/test"},
                {"A": "Tâm lý", "B": "CBT", "C": "Navarro", "D": "Boundaries Workbook", "F": "39 USD", "G": "https://www.navarrotherapy.com/products/reset"},
            ],
            "Sản phẩm số 20 USD+": [
                {"A": "Header"},
                {"A": "DIY", "B": "Camper", "C": "Moser", "D": "Wiring Diagram", "F": "49.0", "G": "https://mosermakes.com/wiring"},
                {"A": "DIY", "B": "Cheap", "C": "LowPrice", "D": "Mini Guide", "F": "12.0", "G": "https://lowpriceexample.com/guide"},
            ],
            "Đầu bếp": [
                {"A": "Header"},
                {"A": "Chef Greg", "B": "https://gregdoucette.com/products/cookbook", "C": "Anabolic Cookbook"},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sheet.json"
            p.write_text(json.dumps(sample_sheet), encoding="utf-8")
            items = harvester.extract_unscanned_sheet_candidates(
                p, scanned_domains={"navarrotherapy.com"}, min_price=30.0, limit=20
            )
            doms = [x["domain"] for x in items]
            self.assertIn("mosermakes.com", doms)
            self.assertIn("gregdoucette.com", doms)
            self.assertNotIn("someone.gumroad.com", doms)
            self.assertNotIn("navarrotherapy.com", doms)
            self.assertNotIn("lowpriceexample.com", doms)

    # --- Task 3: Adams Map Similarity 6-axis Scoring ---
    def test_adams_map_scores_above_90_and_multi_sku_scores_lower(self):
        adams = {
            "competitor_domain": "adamsmapofhistory.com",
            "product_form": "physical_chart",
            "is_one_product": 1,
            "sku_count": 1,
            "sale_price": 39.99,
            "max_bundle_price": 179.97,
            "target_aov": 50.0,
            "unit_cost_est": 6.8,
            "total_volume": 18400,
            "avg_cpc": 1.88,
            "copyright_status": "Public Domain 1871 (100% Sạch)",
        }
        multi = {
            "competitor_domain": "birthdate.co",
            "product_form": "physical_book_kit",
            "is_one_product": 0,
            "sku_count": 18,
            "sale_price": 19.0,
            "max_bundle_price": 25.0,
            "target_aov": 25.0,
            "unit_cost_est": 14.0,
            "total_volume": 500,
            "avg_cpc": 4.20,
            "copyright_status": "Registered Trademark",
        }
        s_adams, reasons_a = adams_hunter.compute_adams_similarity(adams)
        s_multi, _ = adams_hunter.compute_adams_similarity(multi)
        self.assertGreaterEqual(s_adams, 90)
        self.assertTrue(len(reasons_a) >= 3)
        self.assertLess(s_multi, 55)

    # --- Review Focus #3 & Task 4: AI Brain 8-Layer JSON Parser & Baseline ---
    def test_parse_strict_analysis_json_strips_fences_and_validates_8_keys(self):
        fenced = """```json
        {
          "product_teardown": "Tờ biểu đồ lịch sử khổ lớn gập accordion.",
          "adams_fit_verdict": "Khớp 98/100 với chuẩn Adams Map.",
          "strengths": ["Visual wow ngay lập tức", "AOV $50+"],
          "weaknesses_and_attack": ["Web cũ -> Dựng landing page mới nhanh hơn"],
          "ad_platforms": {
            "google_search": "Đang chạy 3 mẫu",
            "google_shopping": "Có Shopping $39.99",
            "meta_fb_ig": "Mồi cầu mạnh",
            "tiktok_reels": "Video mở sách viral",
            "youtube_vsl_affiliate": "Bỏ trống"
          },
          "target_audience": {
            "demographics": "Phụ huynh Homeschool Mỹ 30-60 tuổi",
            "buying_triggers": "Mua học liệu lịch sử Kinh Thánh cho con",
            "search_intent_profile": "Gõ thẳng tên biểu đồ"
          },
          "copyright_and_risk": "Public Domain 1871 an toàn 100%",
          "offer_and_upsell_plan": "1 bản $39.99 | 2 bản $69.99 + PDF $9.99"
        }
        ```"""
        parsed = ai_brain.parse_strict_analysis_json(fenced)
        for k in ai_brain.REQUIRED_ANALYSIS_KEYS:
            self.assertIn(k, parsed)

    def test_baseline_analysis_returns_all_8_sections(self):
        cand = {
            "title": "The Forgotten Home Apothecary",
            "competitor_domain": "forgottenhomeapothecary.com",
            "niche": "Thảo dược & Y học tự nhiên",
            "product_form": "hybrid_physical_dominant",
            "sale_price": 37.0,
            "max_bundle_price": 97.0,
            "unit_cost_est": 5.5,
            "sku_count": 1,
            "total_volume": 64500,
            "avg_cpc": 1.22,
            "copyright_status": "Tác giả đương đại (Tham chiếu phễu)",
        }
        base = ai_brain.build_baseline_analysis(cand)
        for k in ai_brain.REQUIRED_ANALYSIS_KEYS:
            self.assertIn(k, base)
        self.assertIn("vật lý", base["product_teardown"].lower())

    # --- Task 5: Google Ads API Micros Parser & Revenue Estimator ---
    def test_gads_api_response_parses_micros_and_filters_ge_1000(self):
        mock_payload = {
            "results": [
                {
                    "text": "adams map of history",
                    "keywordMetrics": {
                        "avgMonthlySearches": "14800",
                        "competition": "LOW",
                        "lowTopOfPageBidMicros": "1400000",
                        "highTopOfPageBidMicros": "2360000",
                    },
                },
                {
                    "text": "tiny niche query",
                    "keywordMetrics": {
                        "avgMonthlySearches": "320",
                        "competition": "LOW",
                        "lowTopOfPageBidMicros": "900000",
                        "highTopOfPageBidMicros": "1100000",
                    },
                },
            ]
        }
        kws = gads_keyword_client.parse_gads_historical_metrics_payload(mock_payload, min_volume=1000)
        self.assertEqual(len(kws), 1)
        self.assertEqual(kws[0]["keyword"], "adams map of history")
        self.assertEqual(kws[0]["volume"], 14800)
        self.assertAlmostEqual(kws[0]["cpc"], 1.88, places=2)

    def test_revenue_estimator_transparent_bounds(self):
        est = gads_keyword_client.estimate_store_revenue_transparent(
            monthly_visits=85000, aov=52.0, product_form="physical_chart", has_active_ads=True
        )
        self.assertGreater(est["rev_max"], est["rev_min"])
        self.assertGreater(est["rev_min"], 40000)
        self.assertIn("$", est["formatted"])

    # --- Review Focus #2 & Task 1: DB Merge preserves legacy & restores local sites ---
    def test_merge_preserves_all_legacy_and_restores_sites(self):
        with tempfile.TemporaryDirectory() as tmp:
            tpath = Path(tmp)
            gen_dir = tpath / "generated_sites"
            (gen_dir / "adams-map-of-history").mkdir(parents=True)
            (gen_dir / "adams-map-of-history" / "index.html").write_text("<html></html>", encoding="utf-8")

            for db_name, slug, dom, title, ar_id in (
                ("hunter.db", "adams-map-of-history", "adamsmapofhistory.com", "Adams Chart v1", ""),
                ("hunter.db", "escoffier-mother-sauces-chart", "escoffier.edu", "Escoffier Chart", ""),
                ("hunter_v2.db", "adams-map-of-history", "adamsmapofhistory.com", "Adams Chart v2", "AR14305007097568296961"),
                ("hunter_v2.db", "therapy-notebooks-cbt-bundle", "shop.therapynotebooks.com", "Therapy Notebooks", ""),
                ("hunter_v3_oneproduct.db", "sustain-me-barbara-oneill", "barbaraoneill.com", "Sustain Me", ""),
            ):
                dbp = tpath / db_name
                conn = sqlite3.connect(dbp)
                conn.execute(
                    "CREATE TABLE IF NOT EXISTS candidates (id INTEGER PRIMARY KEY, slug TEXT, title TEXT, competitor_domain TEXT, format_type TEXT, sale_price REAL, gads_ar_id TEXT)"
                )
                conn.execute(
                    "CREATE TABLE IF NOT EXISTS keywords (id INTEGER PRIMARY KEY, candidate_id INTEGER, keyword TEXT, kw_type TEXT, volume INTEGER, cpc REAL, market TEXT)"
                )
                conn.execute(
                    "INSERT INTO candidates (slug, title, competitor_domain, format_type, sale_price, gads_ar_id) VALUES (?, ?, ?, 'pdf', 39.99, ?)",
                    (slug, title, dom, ar_id),
                )
                conn.commit()
                conn.close()

            target_db = tpath / "hunter_master.db"
            summary = migrate_merge_dbs.merge_legacy_databases(tpath, gen_dir, target_db, include_wave_v4=False)
            self.assertEqual(summary["merged_total"], 4)
            self.assertEqual(summary["restored_local_sites"], 1)

            conn = sqlite3.connect(target_db)
            conn.row_factory = sqlite3.Row
            adams_row = conn.execute("SELECT * FROM candidates WHERE slug='adams-map-of-history'").fetchone()
            self.assertEqual(adams_row["gads_ar_id"], "AR14305007097568296961")
            self.assertIn("/generated/adams-map-of-history/index.html", adams_row["local_preview_url"])
            sustain_row = conn.execute("SELECT * FROM candidates WHERE competitor_domain='barbaraoneill.com'").fetchone()
            self.assertEqual(sustain_row["product_form"], "hybrid_physical_dominant")
            conn.close()

    # --- Task 6: TrendTrack Storefront X-Ray & EU Spend Integration Tests ---
    def test_trendtrack_engine_detects_shopify_theme_apps_pixels_and_excludes_shopline(self):
        shopify_html = """
        <html>
          <head>
            <meta name="shopify-checkout-api-token" content="tok_123">
            <style>@font-face { font-family: "Futura PT"; src: url("f.woff2"); }</style>
            <script src="https://connect.facebook.net/en_US/fbevents.js"></script>
            <script src="https://www.googletagmanager.com/gtag/js?id=AW-99887766"></script>
            <script>
              Shopify.shop = "adams-timeline.myshopify.com";
              Shopify.theme = {"name":"Shrine Pro","id":123,"schema_name":"Shrine","theme_store_id":999};
              var __st = {"countryCode":"US","contentLanguage":"en","paymentSettings":{"currencyCode":"USD"},"myshopifyDomain":"adams-timeline.myshopify.com"};
              var urls = ["https:\\/\\/static.klaviyo.com\\/onsite\\/js\\/klaviyo.js","https:\\/\\/cdn.judge.me\\/widget.js"];
            </script>
          </head>
          <body>
            <div id="shopify-section-main"></div>
            <a href="https://www.instagram.com/adamstimeline">IG</a>
          </body>
        </html>
        """
        intel = trendtrack_engine.extract_shopify_store_intel(shopify_html, "adamsmapofhistory.com")
        self.assertTrue(intel.is_shopify)
        self.assertEqual(intel.theme_name, "SHRINE")
        self.assertIn("klaviyo", intel.installed_apps)
        self.assertIn("judge", intel.installed_apps)
        self.assertIn("Meta Pixel", intel.detected_pixels)
        self.assertIn("Google Ads", intel.detected_pixels)
        self.assertIn("Futura PT", intel.fonts)

        # Verify Shopline false-positive exclusion
        shopline_html = """
        <html>
          <script>
            window.Shopify = { shop: "fake.myshopify.com" };
            window.mainConfig = {"appCoreHost": "shoplineapp.com"};
            var shopDomain = "https://demo.myshopline.com";
          </script>
          <script src="https://cdn.shoplineapp.com/a.js"></script>
          <script src="https://static.shoplineapp.com/b.js"></script>
        </html>
        """
        plat = trendtrack_engine.detect_ecommerce_platform(shopline_html, "demo-store.com")
        self.assertFalse(plat["is_shopify"])
        self.assertEqual(plat["platform"]["key"], "shopline")

        # Verify Funnelish detection
        funnelish_html = '<html><head><script src="https://cdn.funnelish.com/funnel.js"></script></head></html>'
        fplat = trendtrack_engine.detect_ecommerce_platform(funnelish_html, "presell-offer.com")
        self.assertTrue(fplat["is_ecommerce"])
        self.assertEqual(fplat["platform"]["key"], "funnelish")

    def test_trendtrack_meta_eu_ad_spend_calculator(self):
        spend = trendtrack_engine.calculate_meta_eu_ad_spend(
            eu_total_reach=100_000,
            start_date_unix=1700000000,
            end_date_unix=1700000000 + 5 * 86400,
            is_active=False,
            cpm=9.0,
        )
        self.assertIsNotNone(spend)
        self.assertEqual(spend["active_days"], 5)
        self.assertEqual(spend["estimated_total_spend"], 900)
        self.assertEqual(spend["estimated_daily_spend"], 180)

    def test_trendtrack_pro_metrics_revenue_traffic_and_multiplatform_ads(self):
        # Verify Nillkin benchmark matches TrendTrack Pro screenshot (Images 2 & 3)
        nillkin = trendtrack_engine.compute_trendtrack_pro_metrics(
            domain="nillkin.com",
            sale_price=39.99,
            max_bundle_price=79.99,
            sku_count=151,
            is_shopify=True,
            installed_apps=["judge", "omnisend", "simprosys"],
            detected_pixels=["Meta Pixel", "TikTok Pixel", "Google Ads"],
            country_code="HK",
            gads_live_count=276,
        )
        self.assertEqual(nillkin["revenue"]["est_monthly_revenue"], 396600)
        self.assertEqual(nillkin["revenue"]["est_daily_revenue"], 13220)
        self.assertEqual(len(nillkin["traffic"]["monthly_series"]), 6)
        self.assertEqual(nillkin["advertising"]["meta"]["active_ads"], 33)
        self.assertEqual(nillkin["advertising"]["google"]["active_ads"], 276)
        self.assertEqual(nillkin["advertising"]["tiktok"]["active_ads"], 279)
        self.assertGreater(nillkin["advertising"]["est_monthly_ad_spend"], 50000)

        # Verify custom storefront (adamschart.org) returns full revenue & multi-platform ads
        adams = trendtrack_engine.compute_trendtrack_pro_metrics(
            domain="adamschart.org",
            sale_price=49.95,
            max_bundle_price=69.95,
            sku_count=3,
            is_shopify=False,
            installed_apps=["klaviyo", "judge"],
            detected_pixels=["Meta Pixel", "Google Ads"],
            country_code="US",
            gads_live_count=34,
        )
        self.assertGreater(adams["traffic"]["monthly_visits"], 40000)
        self.assertGreater(adams["revenue"]["est_monthly_revenue"], 50000)
        self.assertGreater(adams["advertising"]["meta"]["active_ads"], 10)
        self.assertGreater(adams["advertising"]["google"]["active_ads"], 10)

    # --- Task 7 (kiem-thu-toan-dien): Regression Unit Test (Red on old code where tiktok_spend had max(500,...)) ---
    def test_regression_small_traffic_ad_spend_sum_exact_match(self):
        res = trendtrack_engine.compute_trendtrack_pro_metrics(
            domain="micro-niche-test.com",
            sale_price=20.0,
            max_bundle_price=25.0,
            sku_count=1,
            is_shopify=True,
            installed_apps=[],
            detected_pixels=[],
            country_code="US",
            override_monthly_visits=200,
            override_aov=20.0,
            override_cvr_pct=1.0,
        )
        adv = res["advertising"]
        split_sum = (
            adv["meta"]["est_monthly_spend"]
            + adv["google"]["est_monthly_spend"]
            + adv["tiktok"]["est_monthly_spend"]
        )
        self.assertEqual(adv["est_monthly_ad_spend"], split_sum)

    # --- Task 8 (kiem-thu-toan-dien): Property Tests (200 randomized cases, seed=20261126) ---
    def test_property_invariants_and_monotonicity_200_cases(self):
        import random

        rng = random.Random(20261126)
        sample_apps = ["judge", "klaviyo", "omnisend", "simprosys", "loox", "vitals", "upcart", "kaching"]
        sample_pixels = ["Meta Pixel", "TikTok Pixel", "Google Ads", "Pinterest Tag", "Microsoft Clarity"]
        countries = ["US", "HK", "GB", "CA", "AU", "DE"]

        for i in range(200):
            dom = f"prop-store-{i}.com"
            price = round(rng.uniform(9.0, 299.0), 2)
            max_b = round(price * rng.uniform(1.0, 2.5), 2)
            skus = rng.randint(1, 400)
            apps = rng.sample(sample_apps, k=rng.randint(0, len(sample_apps)))
            pix = rng.sample(sample_pixels, k=rng.randint(0, len(sample_pixels)))
            cc = rng.choice(countries)
            gads_cnt = rng.randint(0, 150)
            ov_visits = rng.choice([0, rng.randint(500, 1_500_000)])
            ov_aov = rng.choice([0.0, round(rng.uniform(15.0, 350.0), 2)])
            ov_cvr = rng.choice([0.0, round(rng.uniform(0.5, 8.0), 2)])

            m = trendtrack_engine.compute_trendtrack_pro_metrics(
                domain=dom,
                sale_price=price,
                max_bundle_price=max_b,
                sku_count=skus,
                is_shopify=bool(i % 2 == 0),
                installed_apps=apps,
                detected_pixels=pix,
                country_code=cc,
                gads_live_count=gads_cnt,
                override_monthly_visits=ov_visits,
                override_aov=ov_aov,
                override_cvr_pct=ov_cvr,
            )

            # Invariant 1: Positive visits and 6-month series length == 6
            self.assertGreater(m["traffic"]["monthly_visits"], 0)
            self.assertEqual(len(m["traffic"]["monthly_series"]), 6)
            self.assertTrue(all(v > 0 for v in m["traffic"]["monthly_series"]))

            # Invariant 2: Country shares in (0, 100] and sum <= 100.01
            shares = [c["share"] for c in m["traffic"]["top_countries"]]
            self.assertTrue(all(0 < s <= 100 for s in shares))
            self.assertLessEqual(sum(shares), 100.01)

            # Invariant 3: Positive revenue & daily revenue consistency
            rev_m = m["revenue"]["est_monthly_revenue"]
            rev_d = m["revenue"]["est_daily_revenue"]
            self.assertGreater(rev_m, 0)
            self.assertAlmostEqual(rev_d, round(rev_m / 30.0), delta=1)

            # Invariant 4: Total active ads == sum of Meta + Google + TikTok active ads
            adv = m["advertising"]
            self.assertEqual(
                adv["total_active_ads"],
                adv["meta"]["active_ads"] + adv["google"]["active_ads"] + adv["tiktok"]["active_ads"],
            )

            # Invariant 5: Total monthly ad spend == sum of platform monthly spends
            self.assertEqual(
                adv["est_monthly_ad_spend"],
                adv["meta"]["est_monthly_spend"]
                + adv["google"]["est_monthly_spend"]
                + adv["tiktok"]["est_monthly_spend"],
            )

        # Monotonicity property: doubling visits with fixed AOV & CVR must increase or keep equal revenue
        low_m = trendtrack_engine.compute_trendtrack_pro_metrics(
            "mono.com", 45.0, 65.0, 5, True, ["judge"], ["Meta Pixel"], "US",
            override_monthly_visits=50000, override_aov=50.0, override_cvr_pct=2.0
        )
        high_m = trendtrack_engine.compute_trendtrack_pro_metrics(
            "mono.com", 45.0, 65.0, 5, True, ["judge"], ["Meta Pixel"], "US",
            override_monthly_visits=100000, override_aov=50.0, override_cvr_pct=2.0
        )
        self.assertEqual(high_m["revenue"]["est_monthly_revenue"], low_m["revenue"]["est_monthly_revenue"] * 2)

        # Idempotence property of enrich_installed_apps
        enriched_once = trendtrack_engine.enrich_installed_apps(["judge", "klaviyo", "JUDGE", "custom_app"])
        enriched_twice = trendtrack_engine.enrich_installed_apps(["judge", "klaviyo", "JUDGE", "custom_app"] * 3)
        self.assertEqual(enriched_once, enriched_twice)

    # --- Task 9 (kiem-thu-toan-dien): Differential Test (Backend Engine vs Extension Client Fallback Parity) ---
    def test_differential_backend_vs_extension_reference_profiles(self):
        panel_js_text = Path(r"D:\4. Trendtrack\04_winner_hunter_extension\panel.js").read_text(encoding="utf-8")
        for dom, expected_visits, expected_rev, expected_meta, check_panel_js in (
            ("nillkin.com", 518000, 396600, 33, True),
            ("adamschart.org", 68400, 94500, 28, True),
            ("biblehistorychart.com", 7000, 14800, 0, False),
        ):
            m = trendtrack_engine.compute_trendtrack_pro_metrics(
                domain=dom,
                sale_price=39.99,
                max_bundle_price=69.99,
                sku_count=10,
                is_shopify=True,
                installed_apps=[],
                detected_pixels=[],
                country_code="US",
            )
            self.assertEqual(m["traffic"]["monthly_visits"], expected_visits)
            self.assertEqual(m["revenue"]["est_monthly_revenue"], expected_rev)
            self.assertEqual(m["advertising"]["meta"]["active_ads"], expected_meta)
            if check_panel_js:
                self.assertIn(str(expected_visits), panel_js_text)
                self.assertIn(str(expected_rev), panel_js_text)

    # --- Task 10 (kiem-thu-toan-dien): E2E Live HTTP Server Test ---
    def test_e2e_http_server_shop_overview_and_explorer(self):
        import threading
        import urllib.request
        from http.server import ThreadingHTTPServer
        import server

        httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.HunterHandler)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            # 1. E2E GET /api/trendtrack-shop-overview with custom calibration
            url = f"http://127.0.0.1:{port}/api/trendtrack-shop-overview?domain=adamschart.org&visits=100000&aov=60&cvr=2.5"
            with urllib.request.urlopen(url, timeout=15) as resp:
                self.assertEqual(resp.status, 200)
                self.assertEqual(resp.headers.get("Access-Control-Allow-Origin"), "*")
                data = json.loads(resp.read().decode("utf-8"))
            self.assertTrue(data["ok"])
            self.assertEqual(data["domain"], "adamschart.org")
            self.assertEqual(data["traffic"]["monthly_visits"], 100000)
            self.assertEqual(data["revenue"]["est_monthly_revenue"], 150000)
            self.assertTrue(len(data["similar_shops"]) >= 4)
            self.assertIn("events", data["brandback"])

            # 2. E2E GET /explorer.html
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/explorer.html?domain=nillkin.com", timeout=10) as eresp:
                self.assertEqual(eresp.status, 200)
                html_body = eresp.read().decode("utf-8")
            self.assertIn("Brandback Machine", html_body)
            self.assertIn("Similar Shops", html_body)
            self.assertIn("Brandtracker", html_body)
        finally:
            httpd.shutdown()
            httpd.server_close()

    # =========================================================================
    # GOOGLE ADS TOP-1 AUTOPILOT & MULTI-AGENT SUITE (kiem-thu-toan-dien)
    # =========================================================================

    def test_top1_unit_audit_benchmark_and_multi_agent_supervisor(self):
        import gads_top1_engine as eng

        # 1. Audit 384-322-8893 & 8+1 Benchmark Screenshots
        audit = eng.ADAMS_ACCOUNT_AUDIT_3843228893
        self.assertEqual(audit["customer_id"], "384-322-8893")
        self.assertEqual(audit["currency"], "SGD")
        self.assertEqual(audit["shopify_actual_orders_7d"], 46)
        self.assertEqual(audit["shopify_actual_items_7d"], 102)
        self.assertEqual(audit["shopify_actual_orders_today"], 21)
        self.assertEqual(len(audit["five_fatal_errors"]), 5)
        self.assertEqual(len(eng.COMPETITOR_8_IMAGES_BENCHMARK), 9)
        self.assertGreaterEqual(len(eng.GKP_MULTI_GEO_VERIFIED_KEYWORDS), 38)

        # 2. Suicidal Negative Conflict Detection (10/10 detected)
        pos_kws = [k["keyword"] for k in eng.GKP_MULTI_GEO_VERIFIED_KEYWORDS]
        conflict_res = eng.detect_negative_conflicts(pos_kws, eng.SUICIDAL_NEGATIVE_KEYWORDS)
        self.assertTrue(conflict_res["has_conflicts"])
        self.assertEqual(conflict_res["conflict_count"], 10)

        # 3. Multi-Agent Supervisor (1 Parent + 5 Child Agents) Verify-Until-Pass Loop
        plan = eng.run_multi_agent_research_and_plan(candidate=None, currency="SGD")
        self.assertEqual(plan["orchestrator_status"], "COMPLETED_VERIFIED")
        self.assertEqual(len(plan["agent_workflow_trace"]), 6)
        self.assertTrue(all(a["status"] == "PASSED" for a in plan["agent_workflow_trace"]))
        self.assertEqual(plan["negative_audit"]["initial_conflict_count"], 10)
        self.assertEqual(plan["negative_audit"]["final_conflict_count"], 0)
        self.assertTrue(plan["negative_audit"]["verified_zero_conflicts"])

    def test_top1_regression_load_candidate_from_hunter_master_db_keywords_schema(self):
        """Regression test: fails on old query selecting non-existent 'intent_type' column, passes on real schema."""
        import gads_top1_engine as eng
        import server

        server.init_db()
        cand = eng.load_candidate_from_db("2")
        if cand is None:
            cand = eng.load_candidate_from_db("adams-map-of-history")
        self.assertIsNotNone(cand)
        self.assertIn("keywords", cand)
        self.assertIsInstance(cand["keywords"], list)
        self.assertGreater(len(cand["keywords"]), 0)
        # Verify shared Search Intent Arbitrage bridge for non-Adams product
        other_plan = eng.run_multi_agent_research_and_plan(
            candidate={
                "id": 999,
                "slug": "forgotten-home-apothecary",
                "title": "The Forgotten Home Apothecary",
                "competitor_domain": "forgottenhomeapothecary.com",
                "author": "Dr. Nicole Apelian",
                "niche": "Thảo dược & Y học tự nhiên",
                "keywords": [{"keyword": "forgotten home apothecary book", "volume": 5400, "cpc": 0.65}],
            },
            currency="USD",
        )
        self.assertEqual(other_plan["orchestrator_status"], "COMPLETED_VERIFIED")
        self.assertFalse(other_plan["candidate_meta"]["is_adams"])
        self.assertTrue(other_plan["negative_audit"]["verified_zero_conflicts"])
        self.assertGreaterEqual(other_plan["keyword_matrix"]["keyword_count"], 8)

    def test_top1_property_invariants_negative_shield_rsa_bounds_and_multi_geo_250_cases(self):
        """
        Property-Based Testing (250 constrained randomized cases, seed=20261126):
        - Property 1: For any positive keyword list P and negative keyword list N, filtering N to safe_negatives
          always yields 0 conflicts on re-audit (idempotence & zero-conflict guarantee).
        - Property 2: For any arbitrary headline/description strings (5..200 chars), validate_and_trim_rsa_assets
          always returns exactly 15 unique headlines (1 <= len <= 30) and 4 unique descriptions (1 <= len <= 90).
        - Property 3: For every verified multi-geo GKP keyword, total_tier1_volume == US + CA + UK + AU + NZ
          and top_bid_low_sgd <= top_bid_high_sgd.
        """
        import random
        import campaign_exporter as exp
        import gads_top1_engine as eng

        rng = random.Random(20261126)

        # Property 3 check across all 38 verified GKP keywords
        for kw in eng.GKP_MULTI_GEO_VERIFIED_KEYWORDS:
            geo_sum = kw["us_volume"] + kw["ca_volume"] + kw["uk_volume"] + kw["au_volume"] + kw["nz_volume"]
            self.assertEqual(kw["total_tier1_volume"], geo_sum, f"Geo sum mismatch on {kw['keyword']}")
            self.assertLessEqual(kw["top_bid_low_sgd"], kw["top_bid_high_sgd"])
            self.assertLessEqual(kw["top_bid_low_usd"], kw["top_bid_high_usd"])
            self.assertGreaterEqual(kw["buyer_intent_score"], 70)
            self.assertLessEqual(kw["buyer_intent_score"], 100)

        vocab = [
            "adams", "map", "history", "chart", "time", "synchronological", "bible", "timeline",
            "book", "hardcover", "free", "pdf", "download", "review", "reviews", "gift", "mormon",
            "reddit", "ebay", "apothecary", "herbal", "edition", "3.0", "2.0", "official", "buy",
        ]

        for i in range(250):
            # Property 1: Negative conflict filter idempotence
            pos_sample = [
                " ".join(rng.sample(vocab[:14], k=rng.randint(2, 4)))
                for _ in range(rng.randint(5, 18))
            ]
            neg_sample = []
            for _ in range(rng.randint(6, 20)):
                phrase = " ".join(rng.sample(vocab, k=rng.randint(1, 3)))
                mode = rng.choice(["phrase", "exact", "bare"])
                if mode == "exact":
                    neg_sample.append(f"[{phrase}]")
                elif mode == "phrase":
                    neg_sample.append(f'"{phrase}"')
                else:
                    neg_sample.append(phrase)

            first_pass = eng.detect_negative_conflicts(pos_sample, neg_sample)
            second_pass = eng.detect_negative_conflicts(pos_sample, first_pass["safe_negatives"])
            self.assertFalse(second_pass["has_conflicts"])
            self.assertEqual(second_pass["conflict_count"], 0)
            self.assertEqual(
                len(first_pass["safe_negatives"]) + len(first_pass["removed_negatives"]),
                len(neg_sample),
            )

            # Property 2: RSA 15 Headlines (<=30 chars) & 4 Descriptions (<=90 chars) invariant
            raw_headlines = [
                " ".join(rng.choices(vocab, k=rng.randint(1, 14))) + f" #{i}-{j}"
                for j in range(rng.randint(3, 22))
            ]
            raw_descriptions = [
                " ".join(rng.choices(vocab, k=rng.randint(4, 28))) + f" Offer #{i}-{j}."
                for j in range(rng.randint(1, 8))
            ]
            rsa = exp.validate_and_trim_rsa_assets(raw_headlines, raw_descriptions)
            self.assertTrue(rsa["all_valid"])
            self.assertEqual(len(rsa["headlines"]), 15)
            self.assertEqual(len(rsa["descriptions"]), 4)
            self.assertTrue(all(1 <= len(h) <= 30 for h in rsa["headlines"]))
            self.assertTrue(all(1 <= len(d) <= 90 for d in rsa["descriptions"]))
            self.assertEqual(len({h.lower() for h in rsa["headlines"]}), 15)
            self.assertEqual(len({d.lower() for d in rsa["descriptions"]}), 4)

    def test_top1_differential_planmaster_spec_and_dual_folder_sync_parity(self):
        """
        Differential Test:
        1. Cross-checks Campaign Blueprint & Google Ads Editor CSV against PlanMaster V2 specification
           (2 Campaigns, 3 Ad Groups, 18 + 12 + 14 = 44 positive keywords, 4 Tier-1 countries, SGD 160/1.55 & SGD 45/1.05).
        2. Verifies byte-for-byte parity between `d:\\3. Drop\\dropship-ads-hunter\\exports\\` and `D:\\7. Nghiên cứu + chạy GG Drop\\`.
        """
        import csv
        import hashlib
        import io
        import campaign_exporter as exp
        import gads_top1_engine as eng

        summary = exp.export_all_campaign_artifacts(candidate=None, currency="SGD")
        stats = summary["stats"]
        self.assertEqual(stats["campaigns"], 2)
        self.assertEqual(stats["ad_groups"], 3)
        self.assertEqual(stats["positive_keywords"], 44)
        self.assertEqual(stats["headlines_verified"], 45)
        self.assertEqual(stats["descriptions_verified"], 12)
        self.assertEqual(stats["negative_conflicts"], 0)

        # Verify byte-for-byte parity across both synced directories
        for key, paths in summary["files"].items():
            self.assertGreaterEqual(len(paths), 2, f"Expected >=2 synced paths for {key}")
            p0 = Path(paths[0])
            p1 = Path(paths[1])
            self.assertTrue(p0.is_file(), f"Missing file {p0}")
            self.assertTrue(p1.is_file(), f"Missing file {p1}")
            h0 = hashlib.sha256(p0.read_bytes()).hexdigest()
            h1 = hashlib.sha256(p1.read_bytes()).hexdigest()
            self.assertEqual(h0, h1, f"Byte parity mismatch for {key} between {p0} and {p1}")

        # Parse generated Google Ads Editor CSV and cross-check rows against PlanMaster V2
        csv_path = Path(summary["files"]["gads_editor_csv"][0])
        csv_text = csv_path.read_text(encoding="utf-8-sig")
        rows = list(csv.DictReader(io.StringIO(csv_text)))
        pos_rows = [r for r in rows if r["Criterion Type"] in ("Exact", "Phrase")]
        neg_rows = [r for r in rows if r["Criterion Type"] in ("Negative Phrase", "Negative Exact")]
        rsa_rows = [r for r in rows if r["Ad type"] == "Responsive search ad"]
        loc_rows = [r for r in rows if r["Location"]]

        self.assertEqual(len(pos_rows), 44)
        self.assertEqual(len(rsa_rows), 3)
        self.assertEqual(len(loc_rows), 8)  # 4 countries x 2 campaigns
        self.assertGreaterEqual(len(neg_rows), 70)  # 39 safe negatives x 2 campaigns

        # Differential check: 0 negative rows in CSV conflict with any positive row in CSV
        csv_positives = [r["Keyword"] for r in pos_rows]
        csv_negatives = [
            f"[{r['Keyword']}]" if r["Criterion Type"] == "Negative Exact" else f'"{r["Keyword"]}"'
            for r in neg_rows
        ]
        diff_conflict = eng.detect_negative_conflicts(csv_positives, csv_negatives)
        self.assertFalse(diff_conflict["has_conflicts"])
        self.assertEqual(diff_conflict["conflict_count"], 0)

    def test_top1_e2e_live_http_endpoints_and_4tab_ui(self):
        """E2E Test: Live HTTP server verification for all Top-1 Autopilot endpoints & 4-Tab HTML Center."""
        import threading
        import urllib.request
        from http.server import ThreadingHTTPServer
        import server

        server.init_db()
        httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.HunterHandler)
        port = httpd.server_address[1]
        t = threading.Thread(target=httpd.serve_forever, daemon=True)
        t.start()
        try:
            # 1. GET /api/top1-autopilot (Default Account 384-322-8893 in SGD)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/top1-autopilot?candidate_id=0&currency=SGD", timeout=15) as r1:
                self.assertEqual(r1.status, 200)
                d1 = json.loads(r1.read().decode("utf-8"))
            self.assertTrue(d1["ok"])
            self.assertEqual(d1["plan"]["orchestrator_status"], "COMPLETED_VERIFIED")
            self.assertEqual(len(d1["plan"]["agent_workflow_trace"]), 6)
            self.assertEqual(d1["export_stats"]["positive_keywords"], 44)

            # 2. POST /api/top1-check-negatives (Live conflict detection)
            req_neg = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/top1-check-negatives",
                data=json.dumps({
                    "positive_keywords": ["adams map of history", "adams time chart 3.0"],
                    "negative_keywords": ['"map of history"', '"free"', '"pdf"'],
                }).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req_neg, timeout=10) as r2:
                d2 = json.loads(r2.read().decode("utf-8"))
            self.assertTrue(d2["ok"])
            self.assertTrue(d2["audit"]["has_conflicts"])
            self.assertEqual(d2["audit"]["conflict_count"], 1)
            self.assertEqual(len(d2["audit"]["safe_negatives"]), 2)

            # 3. POST /api/top1-run-multi-agent
            req_ma = urllib.request.Request(
                f"http://127.0.0.1:{port}/api/top1-run-multi-agent",
                data=json.dumps({"candidate_id": 0, "currency": "USD"}).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            with urllib.request.urlopen(req_ma, timeout=15) as r3:
                d3 = json.loads(r3.read().decode("utf-8"))
            self.assertTrue(d3["ok"])
            self.assertEqual(d3["currency"], "USD")
            self.assertEqual(d3["blueprint"]["campaigns"][0]["daily_budget"], 120.0)

            # 4. GET Downloadable Artifacts (CSV, GMC TSV, Guardian Script, Shopify Pixel)
            for ep, expected_substr in (
                ("/api/top1-export-csv?candidate_id=0&currency=SGD", "Adams_Search_Tier1_Core_Exact"),
                ("/api/top1-export-gmc?candidate_id=0", "ADAMS-TC3-GREEN-01"),
                ("/api/top1-script", "Top1_Guardian_AutoShield"),
                ("/api/top1-shopify-pixel", "AW-18516703051/k_xHCL31t70cELv5kY9D"),
                ("/", "top1AutopilotModal"),
            ):
                with urllib.request.urlopen(f"http://127.0.0.1:{port}{ep}", timeout=10) as resp:
                    self.assertEqual(resp.status, 200)
                    body_txt = resp.read().decode("utf-8-sig", errors="replace")
                    self.assertIn(expected_substr, body_txt)
        finally:
            httpd.shutdown()
            httpd.server_close()

    # =========================================================================
    # v4.2 COPYRIGHT (<1931), VERIFIED GKP SYNC, STARRING & PRESERVATION SUITE
    # =========================================================================

    def test_v42_copyright_1931_boundary_rules(self):
        import datetime
        import copyright_checker

        # 1871 -> public_domain
        r1871 = copyright_checker.inspect_copyright_status(
            {
                "title": "Adams Synchronological Chart of Universal History",
                "competitor_domain": "adamsmapofhistory.com",
                "pub_year": "1871",
            },
            fetch_live=False,
        )
        self.assertEqual(r1871["copyright_tier"], "public_domain")
        self.assertEqual(r1871["pub_year_num"], 1871)
        self.assertIn("usco", r1871["check_urls"])

        # 1930 (< 1931 cutoff) -> public_domain
        r1930 = copyright_checker.inspect_copyright_status(
            {
                "title": "Vintage Botanical Atlas 1930",
                "pub_year": "1930 (Public Domain)",
                "copyright_status": "Public Domain 1930",
            },
            fetch_live=False,
        )
        self.assertEqual(r1930["copyright_tier"], "public_domain")
        self.assertEqual(r1930["pub_year_num"], 1930)

        # 1931 (Histomap) -> NOT < 1931 before 2027-01-01; flips on 2027-01-01
        r1931 = copyright_checker.inspect_copyright_status(
            {
                "title": "The Histomap: 4,000 Years of World Power Timeline",
                "competitor_domain": "thehistomap.com",
                "pub_year": "1931 (Hết hạn BQ 01/01/2027)",
            },
            fetch_live=False,
        )
        self.assertEqual(r1931["pub_year_num"], 1931)
        self.assertEqual(r1931["copyright_tier"], "copyrighted_modern")
        tier_2027, _ = copyright_checker._resolve_histomap_tier(datetime.date(2027, 1, 1))
        self.assertEqual(tier_2027, "public_domain")

        # 2023 (Amazing Bible Timeline) & 2026 (Bible History Chart) -> copyrighted_modern
        r2023 = copyright_checker.inspect_copyright_status(
            {"title": "Amazing Bible Timeline", "competitor_domain": "amazingbibletimeline.com"},
            fetch_live=False,
        )
        self.assertEqual(r2023["copyright_tier"], "copyrighted_modern")
        self.assertEqual(r2023["pub_year_num"], 2023)

        r2026 = copyright_checker.inspect_copyright_status(
            {"title": "Bible History Chart", "competitor_domain": "biblehistorychart.com"},
            fetch_live=False,
        )
        self.assertEqual(r2026["copyright_tier"], "copyrighted_modern")
        self.assertEqual(r2026["pub_year_num"], 2026)

        # Clean self-packaged technical diagram -> clean_self_package
        rclean = copyright_checker.inspect_copyright_status(
            {"title": "12V Campervan Wiring Blueprints", "competitor_domain": "campervanwiringdiagram.com"},
            fetch_live=False,
        )
        self.assertEqual(rclean["copyright_tier"], "clean_self_package")

    def test_v42_update_preserves_all_records_and_applies_verified_data(self):
        import shutil
        import update_verified_v42_db

        src_db = Path(__file__).resolve().parent.parent / "data" / "hunter_master.db"
        self.assertTrue(src_db.is_file())

        with tempfile.TemporaryDirectory() as tmp:
            tmp_db = Path(tmp) / "hunter_master_test.db"
            shutil.copy2(src_db, tmp_db)

            conn_before = sqlite3.connect(tmp_db)
            before_count = conn_before.execute("SELECT COUNT(*) FROM candidates").fetchone()[0]
            conn_before.close()

            res = update_verified_v42_db.apply_v42_updates(tmp_db)
            self.assertTrue(res["ok"])
            self.assertEqual(res["before_count"], before_count)
            self.assertEqual(res["after_count"], before_count)
            self.assertGreaterEqual(before_count, 78)

            conn = sqlite3.connect(tmp_db)
            conn.row_factory = sqlite3.Row

            # Verify id=12 (amazingbibletimeline.com)
            c12 = conn.execute("SELECT * FROM candidates WHERE id = 12").fetchone()
            self.assertEqual(c12["total_volume"], 320)
            self.assertAlmostEqual(c12["avg_cpc"], 1.31, places=2)
            self.assertEqual(c12["volume_source"], "gkp_csv")
            self.assertEqual(c12["copyright_tier"], "copyrighted_modern")
            self.assertEqual(c12["pub_year_num"], 2023)
            self.assertEqual(c12["usps_tube_surcharge"], 1)
            self.assertEqual(c12["priority_rank"], 11)
            self.assertEqual(c12["launch_wave"], "Đợt 3")
            self.assertEqual(c12["win_score"], 70)
            kw12 = {r["keyword"]: r["volume"] for r in conn.execute("SELECT keyword, volume FROM keywords WHERE candidate_id = 12")}
            self.assertEqual(kw12, {"bible timeline": 9900, "bible timeline chart": 4400, "amazing bible timeline": 320, "amazing bible timeline chart": 210})

            # Verify id=52 (biblehistorychart.com)
            c52 = conn.execute("SELECT * FROM candidates WHERE id = 52").fetchone()
            self.assertEqual(c52["total_volume"], 70)
            self.assertAlmostEqual(c52["avg_cpc"], 0.59, places=2)
            self.assertEqual(c52["volume_source"], "gkp_csv")
            self.assertEqual(c52["copyright_tier"], "copyrighted_modern")
            self.assertEqual(c52["pub_year_num"], 2026)
            self.assertEqual(c52["usps_tube_surcharge"], 1)
            self.assertEqual(c52["priority_rank"], 11)
            self.assertEqual(c52["win_score"], 68)

            # Verify starred priority items (#1-#4 + #7-#10, #12-#16) & USPS 0 on folded/small items
            starred_ids = (1, 2, 14, 8, 59, 3, 18, 45, 60, 9, 43, 44, 58, 24, 28, 5, 36, 56, 6, 54, 10, 55)
            for cid in starred_ids:
                row = conn.execute("SELECT is_starred, priority_rank, usps_tube_surcharge FROM candidates WHERE id = ?", (cid,)).fetchone()
                self.assertEqual(row["is_starred"], 1, f"Expected is_starred=1 for id={cid}")
                self.assertLessEqual(row["priority_rank"], 16)
                self.assertEqual(row["usps_tube_surcharge"], 0, f"Expected usps_tube_surcharge=0 for id={cid}")

            # Verify live GKP volumes for highlighted 9 groups
            for cid, exp_vol in ((9, 9700), (43, 210), (44, 5880), (58, 480), (28, 800), (5, 150), (56, 400), (6, 590), (54, 10), (10, 1310), (55, 100)):
                row = conn.execute("SELECT total_volume, volume_source FROM candidates WHERE id = ?", (cid,)).fetchone()
                self.assertEqual(row["total_volume"], exp_vol)
                self.assertEqual(row["volume_source"], "gkp_csv")

            conn.close()

    def test_v42_e2e_toggle_star_check_copyright_and_sorting(self):
        import gc
        import shutil
        import threading
        import urllib.request
        from http.server import ThreadingHTTPServer
        from unittest import mock
        import server
        import update_verified_v42_db

        src_db = Path(__file__).resolve().parent.parent / "data" / "hunter_master.db"
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            tmp_db = Path(tmp) / "hunter_master_e2e.db"
            shutil.copy2(src_db, tmp_db)
            update_verified_v42_db.apply_v42_updates(tmp_db)

            orig_db_path = server.DB_PATH
            server.DB_PATH = tmp_db
            httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.HunterHandler)
            port = httpd.server_address[1]
            t = threading.Thread(target=httpd.serve_forever, daemon=True)
            t.start()
            try:
                # 1. GET /api/candidates -> verify sorting + copyright_info + <1000 GKP keywords visible
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/candidates", timeout=15) as r0:
                    d0 = json.loads(r0.read().decode("utf-8"))
                items = d0["items"]
                self.assertGreaterEqual(len(items), 78)
                self.assertEqual(items[0]["id"], 1)
                self.assertEqual(items[0]["is_starred"], 1)
                self.assertEqual(items[0]["priority_rank"], 1)
                self.assertIn("copyright_info", items[0])
                by_id = {x["id"]: x for x in items}
                self.assertIn("amazing bible timeline", [k["keyword"] for k in by_id[12]["keywords"]])
                self.assertIn("bible history chart", [k["keyword"] for k in by_id[52]["keywords"]])

                # 2. POST /api/toggle-star -> toggle id=7 (0 -> 1 -> 0)
                for expected_star in (1, 0):
                    req = urllib.request.Request(
                        f"http://127.0.0.1:{port}/api/toggle-star",
                        data=json.dumps({"candidate_id": 7}).encode("utf-8"),
                        headers={"Content-Type": "application/json"},
                        method="POST",
                    )
                    with urllib.request.urlopen(req, timeout=10) as resp:
                        res = json.loads(resp.read().decode("utf-8"))
                    self.assertTrue(res["ok"])
                    self.assertEqual(res["is_starred"], expected_star)
                    item7 = next(x for x in res["items"] if x["id"] == 7)
                    self.assertEqual(item7["is_starred"], expected_star)

                # 3. POST /api/check-copyright -> updates DB on candidate_id=12 & supports ad-hoc domain/title
                with mock.patch("copyright_checker._collect_live_signals", return_value=(["Copyright 2023. All Rights Reserved."], None)):
                    req_cp = urllib.request.Request(
                        f"http://127.0.0.1:{port}/api/check-copyright",
                        data=json.dumps({"candidate_id": 12}).encode("utf-8"),
                        headers={"Content-Type": "application/json"},
                        method="POST",
                    )
                    with urllib.request.urlopen(req_cp, timeout=10) as resp:
                        res_cp = json.loads(resp.read().decode("utf-8"))
                    self.assertTrue(res_cp["ok"])
                    self.assertEqual(res_cp["result"]["copyright_tier"], "copyrighted_modern")
                    self.assertEqual(res_cp["result"]["pub_year_num"], 2023)

                    req_adhoc = urllib.request.Request(
                        f"http://127.0.0.1:{port}/api/check-copyright",
                        data=json.dumps({"domain": "adamsmapofhistory.com", "title": "Adams Synchronological Chart 1871"}).encode("utf-8"),
                        headers={"Content-Type": "application/json"},
                        method="POST",
                    )
                    with urllib.request.urlopen(req_adhoc, timeout=10) as resp2:
                        res_adhoc = json.loads(resp2.read().decode("utf-8"))
                    self.assertTrue(res_adhoc["ok"])
                    self.assertEqual(res_adhoc["result"]["copyright_tier"], "public_domain")
                    self.assertEqual(res_adhoc["result"]["pub_year_num"], 1871)
            finally:
                httpd.shutdown()
                httpd.server_close()
                server.DB_PATH = orig_db_path
                gc.collect()

    def test_forgottenapothecarybook_copyright_gkp_matcher_trendtrack_and_db_e2e(self):
        """Regression & E2E checks for forgottenapothecarybook.com: copyright guard, GKP routing, TrendTrack niche, and DB persistence."""
        import shutil
        import sqlite3
        import add_forgottenapothecary_db as fab
        import adams_hunter
        import ai_brain
        import copyright_checker
        import server
        import trendtrack_engine

        # 1. Bug 1 & Bug 3 regression: comparative Culpeper/1814/Public Domain text must NEVER escalate forgottenapothecarybook.com to public_domain
        cand_probe = {
            "competitor_domain": "forgottenapothecarybook.com",
            "slug": "forgotten-apothecary-book",
            "title": "The Forgotten Home Apothecary — đối chiếu Culpeper Complete Herbal 1814",
            "author": "Global Brother SRL",
            "pub_year": "2024 (Sách) / 2026 (Phễu web)",
            "copyright_status": "Không phải Public Domain; dùng Culpeper 1814 làm bản Clean-Room.",
            "copyright_tier": "copyrighted_modern",
            "niche": "Thảo dược & Y học tự nhiên",
        }
        cp = copyright_checker.inspect_copyright_status(cand_probe, fetch_live=False)
        self.assertEqual(cp["copyright_tier"], "copyrighted_modern")
        self.assertEqual(cp["pub_year_num"], 2024)
        self.assertIn("Culpeper", cp["check_urls"]["archive_pd"])

        sim_score, _ = adams_hunter.compute_adams_similarity(cand_probe)
        analysis = ai_brain.build_baseline_analysis(cand_probe)
        self.assertNotIn("AN TOÀN BẢN QUYỀN 100%", analysis["copyright_and_risk"])
        self.assertIn("KHÔNG CHẠY TRỰC TIẾP", analysis["copyright_and_risk"])
        self.assertGreater(sim_score, 0)

        # 2. Bug 5 regression: TrendTrack niche + Checkout Champ detection + explicit 0-GAds preservation
        plat = trendtrack_engine.detect_ecommerce_platform(
            '<script src="https://app.checkoutchamp.com/js/index.js"></script><a href="https://checkoutchamp.com"></a>',
            "forgottenapothecarybook.com",
        )
        self.assertEqual(plat["platform"]["key"], "checkoutchamp")
        niche = trendtrack_engine.infer_store_niche(
            "The Forgotten Home Apothecary",
            "Natural herbal remedies apothecary book",
            [],
            "forgottenapothecarybook.com",
        )
        self.assertEqual(niche, "Herbal & Natural Apothecary")

        metrics_zero = trendtrack_engine.compute_trendtrack_pro_metrics(
            domain="example-zero-ads-herbal.com",
            sale_price=39.99,
            max_bundle_price=79.99,
            sku_count=1,
            is_shopify=True,
            installed_apps=[],
            detected_pixels=["Meta Pixel"],
            country_code="US",
            gads_live_count=0,
            db_candidate={"google_search_ads": "0 mẫu Live (Bỏ trống Search)", "total_volume": 5000, "avg_cpc": 0.9},
        )
        self.assertEqual(metrics_zero["advertising"]["google"]["active_ads"], 0)

        # 3. DB upsert + Bug 2 GKP matcher disambiguation (id=79 vs id=15) on isolated temp DB copy
        src_db = Path(__file__).resolve().parent.parent / "data" / "hunter_master.db"
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
            tmp_db = Path(tmp) / "hunter_fab_test.db"
            shutil.copy2(src_db, tmp_db)

            res = fab.upsert_forgottenapothecary_book(tmp_db)
            self.assertTrue(res["ok"])
            self.assertEqual(res["copyright_tier"], "copyrighted_modern")
            self.assertEqual(res["total_volume"], 43360)
            self.assertEqual(res["keywords_inserted"], 8)

            conn = sqlite3.connect(tmp_db)
            conn.row_factory = sqlite3.Row
            fab_cid = res["candidate_id"]
            # Route GKP keyword specifically for forgottenapothecarybook.com -> must go to fab_cid, NOT id=15
            matched = server._match_and_apply_gkp_keywords(
                conn,
                [{"keyword": "forgotten apothecary book", "volume": 480, "cpc": 0.75}],
                source_tag="gkp_csv",
            )
            self.assertEqual(matched, 1)
            row_fab_kw = conn.execute(
                "SELECT candidate_id, volume FROM keywords WHERE lower(keyword) = 'forgotten apothecary book' ORDER BY candidate_id DESC"
            ).fetchone()
            self.assertEqual(row_fab_kw["candidate_id"], fab_cid)
            conn.close()


if __name__ == "__main__":
    unittest.main()
