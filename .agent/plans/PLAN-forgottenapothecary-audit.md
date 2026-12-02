# MEPS v1.0 Master Plan — Audit Toàn Diện `forgottenapothecarybook.com` & Tích Hợp Vào Tool

- **Mục tiêu:** Điều tra thực chứng 100% website `https://www.forgottenapothecarybook.com/` theo chuẩn kiểm toán 7 Agent (sản phẩm/phễu, chủ sở hữu, bản quyền `<1931`/USCO/USPTO, Meta Ad Library, Google Ads Transparency & Policy Y tế/Bridge Page, GKP Hoa Kỳ thật, doanh thu/kinh tế đơn vị, Trendtrack) để trả lời dứt khoát có phù hợp chạy Google Ads theo chiến lược hiện tại hay không, đồng thời nạp đầy đủ vào `data/hunter_master.db` và hiển thị sạch trên `http://127.0.0.1:8765/`.
- **Đội hình 7 Agent (`squad-7-agent-template`):** 1 AI Lead (`Gemini 4 Hydrogen`) + 5 Execution Workers (W1–W5) + 1 Continuous Monitor (W6).

```yaml
meps_version: "1.0"
dag_waves:
  - wave_id: "W0"
    depends_on: []
    tasks: ["TASK-W1-WEB-COPYRIGHT", "TASK-W2-LIVE-BROWSER-ADS-GKP", "TASK-W3-GADS-POLICY", "TASK-W4-ECONOMICS-PIVOT", "TASK-W5-TOOL-SPEC", "TASK-W6-MONITOR"]
  - wave_id: "W1"
    depends_on: ["W0"]
    tasks: ["TASK-LEAD-INTEGRATE-TEST-UI"]

tasks:
  - task_id: "TASK-W1-WEB-COPYRIGHT"
    role: "Product Funnel & Copyright Auditor"
    model: "pro"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w1_product_copyright.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/data/hunter_master.db"
      - "d:/3. Drop/dropship-ads-hunter/server.py"
      - "d:/3. Drop/dropship-ads-hunter/static/index.html"
    io_contract:
      inputs: ["https://www.forgottenapothecarybook.com/", "USCO/USPTO/Archive.org"]
      outputs: ["Live funnel anatomy, pricing/upsells, checkout domain/affiliate network, copyright & trademark verdict vs <1931 PD"]
      exported_symbols: ["Verdict & Evidence Table in w1_product_copyright.md"]
      invariants: ["Zero Hang Policy on HTTP/script probes", "Only verified observed data"]
    verification_cmd: "Confirm w1_product_copyright.md exists with full evidence"
    acceptance_criteria:
      - "Live HTML/checkout/WHOIS/pixel inspection of forgottenapothecarybook.com"
      - "Exact copyright/trademark risk and comparison with pre-1931 PD herbal works"

  - task_id: "TASK-W2-LIVE-BROWSER-ADS-GKP"
    role: "Browser Ad Library & GKP Inspector"
    model: "inherit"
    workspace: "inherit"
    owned_files: []
    forbidden_files: []
    io_contract:
      inputs: ["Meta Ad Library", "Google Ads Transparency", "Google Ads Keyword Planner (US, USD)"]
      outputs: ["Verified Meta active ads/fanpages count, Google Ads advertisers count, live US GKP Search Volume & CPC for apothecary/herbal keywords"]
      exported_symbols: ["Structured JSON/Markdown report via agent reply"]
      invariants: ["Stop immediately if CAPTCHA appears", "Zero fabrication"]
    verification_cmd: "Live browser inspection complete"
    acceptance_criteria:
      - "Meta Ad Library search for forgottenapothecarybook.com + Forgotten Apothecary + Forgotten Home Apothecary"
      - "Google Ads Transparency + Google Keyword Planner US monthly volume & bid range"

  - task_id: "TASK-W3-GADS-POLICY"
    role: "Google Ads Policy & Competitor Analyst"
    model: "flash"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w3_google_ads_policy.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/data/hunter_master.db"
    io_contract:
      inputs: ["forgottenapothecarybook.com analysis", "Google Ads Healthcare/Misrepresentation/Bridge Page/GMC Shopping rules"]
      outputs: ["Competition intensity, exact Google Ads policy ban triggers, safe vs unsafe angle analysis"]
      exported_symbols: ["Google Ads Policy Matrix in w3_google_ads_policy.md"]
      invariants: ["Zero Hang Policy", "Cite observed claims/competitors only"]
    verification_cmd: "Confirm w3_google_ads_policy.md exists"
    acceptance_criteria:
      - "Audit Healthcare/Medical claims risk, eBook GMC Shopping ban, Bridge Page risk, Trademark risk"

  - task_id: "TASK-W4-ECONOMICS-PIVOT"
    role: "Unit Economics & Clean-Room Advisor"
    model: "flash"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w4_economics_strategy.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/data/hunter_master.db"
    io_contract:
      inputs: ["US GKP/funnel pricing benchmarks", "id=5/15/30/36 DB benchmarks", "USPS 2026 rules"]
      outputs: ["Realistic Meta/Google spend & revenue estimate, P&L model, Go/No-Go + Clean-Room PD <1931 pivot recommendation"]
      exported_symbols: ["Economics & Verdict in w4_economics_strategy.md"]
      invariants: ["No hallucinated metrics", "Objective pros/cons for Anh Dũng iu"]
    verification_cmd: "Confirm w4_economics_strategy.md exists"
    acceptance_criteria:
      - "Objective comparison: running forgottenapothecarybook model vs clean-room PD herbal wall chart/bundle"

  - task_id: "TASK-W5-TOOL-SPEC"
    role: "Tool Schema & Trendtrack Spec Researcher"
    model: "flash"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w5_tool_integration_spec.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/data/hunter_master.db"
      - "d:/3. Drop/dropship-ads-hunter/server.py"
    io_contract:
      inputs: ["server.py", "copyright_checker.py", "trendtrack_engine.py", "ai_brain.py", "id=15 in DB"]
      outputs: ["Exact column mapping, Trendtrack profile spec, duplicate/overlap handling vs id=15"]
      exported_symbols: ["Integration Spec in w5_tool_integration_spec.md"]
      invariants: ["Read-only inspection of source files"]
    verification_cmd: "Confirm w5_tool_integration_spec.md exists"
    acceptance_criteria:
      - "Exact DB insert/update column map and Trendtrack/Copyright rule recommendations"

  - task_id: "TASK-W6-MONITOR"
    role: "Continuous QA Monitor"
    model: "flash"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-forgottenapothecary/w6_monitor_qa.md"
    forbidden_files: []
    io_contract:
      inputs: ["W1-W5 transcripts and owned_files"]
      outputs: ["Real-time alert on blocks/contradictions + final QA cross-check report"]
      exported_symbols: ["w6_monitor_qa.md"]
      invariants: ["Use schedule 30-40s max 3 ticks, NEVER shell sleep", "Alert AI Lead immediately on mismatch"]
    verification_cmd: "Confirm w6_monitor_qa.md exists"
    acceptance_criteria:
      - "Verify data consistency across all 5 workers"

  - task_id: "TASK-LEAD-INTEGRATE-TEST-UI"
    role: "AI Lead DB Writer & UI Verifier"
    model: "inherit"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/data/hunter_master.db"
      - "d:/3. Drop/dropship-ads-hunter/trendtrack_engine.py"
      - "d:/3. Drop/dropship-ads-hunter/copyright_checker.py"
      - "d:/3. Drop/dropship-ads-hunter/tests/test_v4_suite.py"
    forbidden_files: []
    io_contract:
      inputs: ["W0 audited reports from W1-W6"]
      outputs: ["forgottenapothecarybook.com added to tool DB + regression tests passing + live Playwright check on http://127.0.0.1:8765/"]
      exported_symbols: ["Updated DB record & verified test suite"]
      invariants: ["Zero-loss DB check", "kiem-thu-toan-dien T0-T2 verification"]
    verification_cmd: "python -m unittest discover -s tests -v"
    acceptance_criteria:
      - "All 78+1=79 records valid in hunter_master.db, 0 console errors in Playwright"
