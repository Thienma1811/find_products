```yaml
meps_version: "1.0"
project: "Thẩm định đầu tư AmazingBibleTimeline.com & BibleHistoryChart.com + Xếp hạng 16 kèo không bản quyền"
lead_agent: "AI Lead (Argon 4 High)"
audit_dir: "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible"

dag_waves:
  - wave_id: "W1"
    depends_on: []
    tasks: ["TASK-W1", "TASK-W2", "TASK-W3", "TASK-W4", "TASK-W5"]
  - wave_id: "W2"
    depends_on: ["W1"]
    tasks: ["TASK-W6-MONITOR"]

tasks:
  - task_id: "TASK-W1"
    role: "Product, Tech Stack & Copyright (<1931) Auditor"
    model: "pro"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w1_product_copyright.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/server.py"
      - "d:/3. Drop/dropship-ads-hunter/static/index.html"
    io_contract:
      inputs: ["https://amazingbibletimeline.com/", "https://biblehistorychart.com/"]
      outputs: ["w1_product_copyright.md: mô tả chi tiết sản phẩm, chủ đề tôn giáo/homeschool, nền tảng CMS (WordPress/Woo vs Shopify), giá bán, upsell, kích thước, bản quyền <1931 vs thiết kế hiện đại"]
      exported_symbols: ["product_summary", "cms_platform", "copyright_verdict"]
      invariants:
        - "Zero fabricated dates or URLs; cite exact page text/metadata observed"
        - "Strict Zero Hang Policy for all terminal probes (NotificationTimeoutSeconds + try/finally timeout)"
    verification_cmd: "test -f w1_product_copyright.md"
    acceptance_criteria:
      - "Xác minh live cả 2 domain, cấu trúc giá/SKU/kích thước thật"
      - "Kết luận rõ sản phẩm có phải xuất bản <1931 không và phân biệt phần nào Public Domain vs phần nào thuộc bản quyền hiện đại của tác giả/shop"

  - task_id: "TASK-W2"
    role: "Meta Ad Library & Browser Live Inspector"
    model: "inherit"
    workspace: "inherit"
    owned_files:
      - "Message output to Lead (no filesystem access on browser subagent)"
    forbidden_files:
      - "All repo files"
    io_contract:
      inputs: ["Meta Ad Library URLs for amazingbibletimeline.com, biblehistorychart.com, brand queries"]
      outputs: ["Số lượng fanpage/nhà quảng cáo đang chạy Meta Ads, số lượng mẫu Ads active, định dạng creative, trạng thái Google Ads Transparency trên Chrome, và kiểm tra Chrome có đang login sẵn ads.google.com không"]
      exported_symbols: ["meta_fanpage_count", "meta_ads_count", "gads_login_status"]
      invariants:
        - "Never bypass CAPTCHA or login walls; if gated, stop and report exact URL/gate"
    verification_cmd: "Browser snapshot/text verification"
    acceptance_criteria:
      - "Kiểm tra trực tiếp Meta Ad Library (All countries + US) cho cả tên domain lẫn cụm từ khoá brand"
      - "Báo cáo chính xác từng tên Fanpage thấy được hoặc báo rõ nếu có 0 Ads / bị chặn đăng nhập"

  - task_id: "TASK-W3"
    role: "Google Ads & Search/Shopping Competitor Analyst"
    model: "pro"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w3_google_ads_comp.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/server.py"
    io_contract:
      inputs: ["amazingbibletimeline.com", "biblehistorychart.com", "Google Ads Transparency & Search/Shopping queries"]
      outputs: ["w3_google_ads_comp.md: danh sách đối thủ chạy Google Search & Shopping, AR-ID, mức độ cạnh tranh, ước lượng ngân sách/doanh thu minh bạch"]
      exported_symbols: ["google_competitors", "competition_level", "spend_rev_estimate"]
      invariants:
        - "No blind RPC blasting if HTTP 429 occurs; record real AR-ID and search evidence"
    verification_cmd: "test -f w3_google_ads_comp.md"
    acceptance_criteria:
      - "Liệt kê rõ đối thủ đang chạy Google Search/Shopping cho 2 ngách này"
      - "Đánh giá định lượng mức độ cạnh tranh (CPC, mật độ quảng cáo, giá Shopping)"

  - task_id: "TASK-W4"
    role: "Keyword Planner Analyst & 16-Product Priority Ranker"
    model: "pro"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w4_gkp_and_ranking.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/server.py"
    io_contract:
      inputs: ["data/hunter_master.db", "data/gkp_inbox/", "live search/GKP records"]
      outputs: ["w4_gkp_and_ranking.md: báo cáo chi tiết Volume & CPC từng từ khoá (phân tách rõ số GKP thật từ DB vs số ước tính tham chiếu) + Bảng xếp hạng ưu tiên chạy trước cho 16 sản phẩm không bản quyền"]
      exported_symbols: ["keyword_planner_report", "priority_ranking_16"]
      invariants:
        - "Never label estimated volume/CPC as real Google Keyword Planner export; distinguish real GKP CSV rows vs estimated seeds"
    verification_cmd: "test -f w4_gkp_and_ranking.md"
    acceptance_criteria:
      - "Đủ bảng từ khoá chính & phụ cho Bible Timeline / Bible History Chart + Adams Map"
      - "Hoàn thiện bảng xếp hạng thứ tự ưu tiên từ #1 đến #16 theo tỷ số Rủi ro/Lợi nhuận/Khả thi"

  - task_id: "TASK-W5"
    role: "Trendtrack Feasibility & Objective Investment Advisor"
    model: "pro"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w5_trendtrack_and_risk.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/server.py"
    io_contract:
      inputs: ["w1-w4 findings or direct live inspection", "Trendtrack capabilities & limitations"]
      outputs: ["w5_trendtrack_and_risk.md: đánh giá có cần mượn Trendtrack không (chỉ rõ Shopify vs WooCommerce/custom site trên Trendtrack), mô hình ước lượng ngân sách & doanh thu, những điểm thiếu sót anh cần lưu ý, tư vấn khách quan Nên hay Không Nên đầu tư"]
      exported_symbols: ["trendtrack_verdict", "blind_spots", "investment_recommendation"]
      invariants:
        - "No Trendtrack bypassing; evaluate honestly as a user tool"
    verification_cmd: "test -f w5_trendtrack_and_risk.md"
    acceptance_criteria:
      - "Trả lời dứt khoát có cần mượn Trendtrack không và tại sao"
      - "Chỉ ra >= 5 góc mù / rủi ro thực tế về kích thước đóng gói, ship, bản quyền, mùa vụ, và biên lãi"

  - task_id: "TASK-W6-MONITOR"
    role: "Continuous QA Monitor & Blocker Watchdog"
    model: "flash"
    workspace: "inherit"
    owned_files:
      - "d:/3. Drop/dropship-ads-hunter/.agent/audit-bible/w6_monitor_qa.md"
    forbidden_files:
      - "d:/3. Drop/dropship-ads-hunter/server.py"
    io_contract:
      inputs: ["All 5 worker conversationIds and w1..w5 reports"]
      outputs: ["w6_monitor_qa.md: báo cáo giám sát tiến độ, kiểm tra mâu thuẫn chéo giữa các agent, phát hiện thiếu sót/tắc nghẽn báo cáo ngay về Lead"]
      exported_symbols: ["qa_status", "gaps_found", "rework_requests"]
      invariants:
        - "Check every worker report against all 7 questions from Anh Dũng iu"
    verification_cmd: "test -f w6_monitor_qa.md"
    acceptance_criteria:
      - "Kiểm chứng 100% đầu việc của 5 worker không sót câu hỏi nào, báo ngay mọi lỗi/tắc nghẽn về Lead"
```
