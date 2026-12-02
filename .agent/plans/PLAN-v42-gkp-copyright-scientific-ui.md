```yaml
meps_version: "1.0"
project: "Dropship Ads Hunter v4.2 — Live GKP Sync, Copyright Checker Restore, Scientific Table & 7-Agent System Rule"
lead_agent: "AI Lead (Gemini 4 Hydrogen / Argon High)"

dag_waves:
  - wave_id: "W1"
    depends_on: []
    tasks: ["TASK-W1-GKP-LIVE", "TASK-W2-COPYRIGHT-MOD", "TASK-W5-NINE-PLAYBOOK"]
  - wave_id: "W2"
    depends_on: ["W1"]
    tasks: ["TASK-W3-BACKEND-SYNC", "TASK-W4-SCIENTIFIC-UI"]
  - wave_id: "W3"
    depends_on: ["W1", "W2"]
    tasks: ["TASK-W6-MONITOR"]

tasks:
  - task_id: "TASK-W1-GKP-LIVE"
    role: "Browser Live Keyword Planner Extractor"
    model: "inherit"
    owned_files: ["Message report to Lead with exact GKP US numbers for #7-#10 & #12-#16"]
  - task_id: "TASK-W2-COPYRIGHT-MOD"
    role: "Copyright Checker Module & Trendtrack Bugfix"
    model: "pro"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/copyright_checker.py"
      - "d:/3. Drop/dropship-ads-hunter/trendtrack_engine.py"
    io_contract:
      exported_symbols:
        - "inspect_copyright_status(candidate: dict, fetch_live: bool = False) -> dict"
        - "Returns: copyright_tier ('public_domain'|'clean_self_package'|'copyrighted_modern'), pub_year_num (int), copyright_badge_label (str), copyright_detail (str), check_urls (dict)"
  - task_id: "TASK-W3-BACKEND-SYNC"
    role: "DB Live Data Updater, Schema v4.2 & Server Endpoints"
    model: "pro"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/update_verified_v42_db.py"
      - "d:/3. Drop/dropship-ads-hunter/server.py"
      - "d:/3. Drop/dropship-ads-hunter/migrate_merge_dbs.py"
      - "d:/3. Drop/dropship-ads-hunter/tests/test_v4_suite.py"
    io_contract:
      exported_endpoints:
        - "POST /api/check-copyright"
        - "POST /api/toggle-star"
  - task_id: "TASK-W4-SCIENTIFIC-UI"
    role: "Scientific Table Redesign & Copyright UI Restoration"
    model: "pro"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/static/index.html"
  - task_id: "TASK-W5-NINE-PLAYBOOK"
    role: "9 Highlighted Products Legal & Launch Playbook"
    model: "flash"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w5_highlighted_9_playbook.md"
  - task_id: "TASK-W6-MONITOR"
    role: "Continuous QA Monitor & Blocker Watchdog"
    model: "flash"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w6_v42_monitor.md"
```
