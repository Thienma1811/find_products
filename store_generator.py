# -*- coding: utf-8 -*-
"""1-Click Competitor Dissector -> (Optional OpenAI CRO/Image) -> (Claude Opus 5.5 or Instant Human Studio Engine) -> Local HTML File."""

import html
import json
import os
import re
from pathlib import Path
from harvester import inspect_competitor_store


OUTPUT_ROOT = Path(__file__).resolve().parent / "generated_sites"


def _slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return s[:48] or "custom-store"


def dissect_with_openai_if_available(scraped: dict, candidate: dict, openai_key: str) -> str:
    """Optional Stage 1: Use OpenAI API to dissect competitor funnel & craft image/copy brief if OPENAI_API_KEY is provided."""
    base_brief = (
        f"# Product & Competitor Conversion Brief\n"
        f"- Product Title: {candidate.get('title') or scraped.get('title')}\n"
        f"- Author / Origin: {candidate.get('author', 'Heritage Edition')}\n"
        f"- Format & Unit Cost Advantage: {candidate.get('format_label', 'Large Fold-Out Print + Digital Edition')}\n"
        f"- Competitor Analyzed: {scraped.get('domain')} (Shopify: {scraped.get('is_shopify')})\n"
        f"- Base Offer Price: ${candidate.get('sale_price') or scraped.get('sale_price') or 39.99:.2f}\n"
        f"- Target AOV: ${candidate.get('target_aov', 52.00):.2f}\n"
        f"- Upsell Stack: {candidate.get('upsell_blueprint', 'Magnetic Wood Hanger ($19.99) + Magnifier ($14.99) + Digital Searchable PDF ($9.99)')}\n"
        f"- Observed Competitor Headings: {', '.join(scraped.get('headings', [])[:8]) or 'Direct-to-consumer single-product buy box'}\n"
    )
    if not openai_key:
        return base_brief

    try:
        import urllib.request

        payload = {
            "model": "gpt-4o",
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Analyze the competitor e-commerce product data and produce a concise, concrete conversion "
                        "architecture brief (headline, 4 concrete product proof points, 3 bundle tiers, 2 order bumps, "
                        "3 realistic US buyer reviews, and 4 FAQs). Plain American English, zero marketing clichés."
                    ),
                },
                {"role": "user", "content": base_brief},
            ],
        }
        req = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {openai_key}"},
        )
        with urllib.request.urlopen(req, timeout=25) as resp:
            res = json.loads(resp.read().decode("utf-8", errors="replace"))
            ai_notes = res["choices"][0]["message"]["content"]
            return base_brief + "\n## OpenAI CRO Dissection\n" + ai_notes
    except Exception as exc:
        return base_brief + f"\n(OpenAI step skipped: {exc})\n"


def _build_studio_local_html(candidate: dict, scraped: dict) -> str:
    """Human-crafted American print/editorial DTC storefront template (zero AI slop, works offline immediately)."""
    title = html.escape(candidate.get("title") or scraped.get("title") or "Heritage Collector's Edition")
    clean_title = re.sub(r"^\[Case Mẫu.*?\]\s*", "", title)
    author = html.escape(candidate.get("author") or "Archival Press Edition")
    niche = candidate.get("niche") or "Lịch sử & Kinh Thánh"
    fmt = html.escape(candidate.get("format_label") or "Archival Fold-Out Print & Digital Companion")
    base_price = float(candidate.get("sale_price") or scraped.get("sale_price") or 39.99)
    compare_price = round(base_price * 1.45, 2)
    bundle2_price = round(base_price * 1.65, 2)
    bundle3_price = round(base_price * 2.25, 2)
    img_url = html.escape(
        candidate.get("image_url")
        or scraped.get("image_url")
        or "https://archive.org/services/img/synchronological00adam"
    )
    comp_domain = html.escape(scraped.get("domain") or candidate.get("competitor_domain") or "adamsmapofhistory.com")

    is_digital = candidate.get("format_type") == "pdf"
    shipping_line = (
        "Instant PDF download + printable high-resolution files delivered to your inbox in 60 seconds"
        if is_digital
        else "Ships flat in reinforced archival board from our US fulfillment partner · 5–7 business days · Free shipping over $65"
    )
    bump1_label = "Interactive Searchable PDF + iPad Edition" if not is_digital else "Printable Wall Cheat-Sheet Poster Pack (PDF)"
    bump1_price = 9.99
    bump2_label = "Solid Walnut Magnetic Wall Hanger (24-inch)" if not is_digital else "30-Day Guided Implementation Workbook"
    bump2_price = 19.99 if not is_digital else 14.99

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{clean_title} — Archival Study Edition</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {{
      --paper: #FAF8F4;
      --surface: #FFFFFF;
      --ink: #1C1B18;
      --muted: #5F5C54;
      --line: #E5E0D5;
      --accent: #1F4D3A;
      --accent-hover: #16382A;
      --warm-highlight: #F2ECE1;
      --gold: #B07D2B;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--paper);
      color: var(--ink);
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      font-size: 16px;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }}
    h1, h2, h3, .serif {{
      font-family: 'Newsreader', Georgia, serif;
      font-weight: 500;
      letter-spacing: -0.015em;
      line-height: 1.18;
    }}
    .topbar {{
      background: #1C1B18;
      color: #F5F2EB;
      text-align: center;
      padding: 9px 16px;
      font-size: 13px;
      font-weight: 500;
    }}
    header {{
      border-bottom: 1px solid var(--line);
      background: var(--surface);
    }}
    .nav-wrap {{
      max-width: 1160px;
      margin: 0 auto;
      padding: 16px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }}
    .brand {{
      font-family: 'Newsreader', Georgia, serif;
      font-size: 22px;
      font-weight: 600;
      color: var(--ink);
      text-decoration: none;
    }}
    .nav-links {{
      display: flex;
      gap: 28px;
      font-size: 14px;
      color: var(--muted);
    }}
    .nav-links a {{ color: inherit; text-decoration: none; }}
    .nav-links a:hover {{ color: var(--ink); }}
    .container {{
      max-width: 1160px;
      margin: 0 auto;
      padding: 40px 24px 80px;
    }}
    .product-grid {{
      display: grid;
      grid-template-columns: 1.08fr 0.92fr;
      gap: 52px;
      align-items: start;
    }}
    @media (max-width: 900px) {{
      .product-grid {{ grid-template-columns: 1fr; gap: 32px; }}
      .nav-links {{ display: none; }}
    }}
    .gallery-main {{
      background: var(--surface);
      border: 1px solid var(--line);
      padding: 28px;
      display: flex;
      align-items: center;
      justify-content: center;
      min-height: 480px;
    }}
    .gallery-main img {{
      max-width: 100%;
      max-height: 460px;
      object-fit: contain;
      box-shadow: 0 14px 34px rgba(28, 27, 24, 0.12);
    }}
    .gallery-notes {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
      margin-top: 14px;
    }}
    .note-box {{
      background: var(--warm-highlight);
      padding: 12px 14px;
      font-size: 13px;
      color: var(--ink);
      border: 1px solid var(--line);
    }}
    .note-box span {{
      display: block;
      color: var(--muted);
      font-size: 12px;
      margin-top: 2px;
    }}
    .rating-row {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 14px;
      color: var(--muted);
      margin-bottom: 10px;
    }}
    .stars {{ color: var(--gold); letter-spacing: 1px; font-size: 15px; }}
    .product-title {{
      font-size: 36px;
      margin-bottom: 10px;
    }}
    .byline {{
      font-size: 14px;
      color: var(--muted);
      margin-bottom: 18px;
    }}
    .price-row {{
      display: flex;
      align-items: baseline;
      gap: 12px;
      padding-bottom: 18px;
      border-bottom: 1px solid var(--line);
      margin-bottom: 20px;
      font-variant-numeric: tabular-nums;
    }}
    .price-current {{ font-size: 28px; font-weight: 700; color: var(--ink); }}
    .price-compare {{ font-size: 17px; color: var(--muted); text-decoration: line-through; }}
    .save-pill {{
      background: #E7F3EC;
      color: var(--accent);
      font-size: 12px;
      font-weight: 600;
      padding: 3px 9px;
      border-radius: 3px;
    }}
    .lead-copy {{
      font-size: 15px;
      color: #3A3833;
      margin-bottom: 22px;
    }}
    .section-label {{
      font-size: 13px;
      font-weight: 600;
      color: var(--ink);
      margin-bottom: 10px;
    }}
    .tier-list {{
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin-bottom: 20px;
    }}
    .tier-item {{
      border: 1.5px solid var(--line);
      background: var(--surface);
      padding: 13px 16px;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      transition: border-color 0.15s ease;
    }}
    .tier-item.active {{
      border-color: var(--accent);
      background: #F5FAF7;
    }}
    .tier-left {{ display: flex; align-items: center; gap: 12px; }}
    .radio-dot {{
      width: 18px;
      height: 18px;
      border-radius: 50%;
      border: 2px solid #9E9A90;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }}
    .tier-item.active .radio-dot {{ border-color: var(--accent); }}
    .tier-item.active .radio-dot::after {{
      content: '';
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: var(--accent);
    }}
    .tier-name {{ font-weight: 600; font-size: 14.5px; }}
    .tier-sub {{ font-size: 12.5px; color: var(--muted); }}
    .tier-price {{ font-weight: 700; font-variant-numeric: tabular-nums; font-size: 15px; }}
    .bumps {{
      background: var(--warm-highlight);
      border: 1px solid var(--line);
      padding: 14px 16px;
      margin-bottom: 20px;
    }}
    .bump-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 7px 0;
      font-size: 13.5px;
      cursor: pointer;
    }}
    .bump-row + .bump-row {{ border-top: 1px dashed #D6CFC1; }}
    .bump-row input {{ accent-color: var(--accent); width: 16px; height: 16px; margin-right: 10px; }}
    .cta-btn {{
      width: 100%;
      background: var(--accent);
      color: #FFFFFF;
      border: none;
      padding: 17px 24px;
      font-size: 16px;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 10px;
      font-variant-numeric: tabular-nums;
    }}
    .cta-btn:hover {{ background: var(--accent-hover); }}
    .ship-note {{
      font-size: 13px;
      color: var(--muted);
      margin-top: 12px;
      line-height: 1.5;
    }}
    .editorial-band {{
      margin-top: 72px;
      padding-top: 56px;
      border-top: 1px solid var(--line);
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 36px;
    }}
    @media (max-width: 800px) {{
      .editorial-band {{ grid-template-columns: 1fr; }}
    }}
    .editorial-band h3 {{ font-size: 22px; margin-bottom: 8px; }}
    .editorial-band p {{ font-size: 14.5px; color: var(--muted); }}
    .reviews-section {{
      margin-top: 72px;
      padding-top: 56px;
      border-top: 1px solid var(--line);
    }}
    .reviews-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 24px;
      margin-top: 28px;
    }}
    @media (max-width: 800px) {{
      .reviews-grid {{ grid-template-columns: 1fr; }}
    }}
    .review-card {{
      background: var(--surface);
      border: 1px solid var(--line);
      padding: 22px;
    }}
    .review-card p {{ font-size: 14.5px; color: #2F2D28; margin: 10px 0 14px; }}
    .reviewer {{ font-size: 13px; font-weight: 600; color: var(--ink); }}
    .verified {{ color: var(--accent); font-weight: 500; margin-left: 6px; }}
    .dev-banner {{
      margin-top: 64px;
      padding: 16px 20px;
      background: #EFECE6;
      border: 1px solid var(--line);
      font-size: 12.5px;
      color: var(--muted);
      display: flex;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 8px;
    }}
  </style>
</head>
<body>
  <div class="topbar">Archival Restoration Press · 30-Day Money-Back Guarantee · Free US Shipping on Orders $65+</div>
  <header>
    <div class="nav-wrap">
      <a href="#" class="brand">Heritage Study Press</a>
      <nav class="nav-links">
        <a href="#details">Inside the Edition</a>
        <a href="#specs">Specifications</a>
        <a href="#reviews">Reader Notes (418)</a>
      </nav>
    </div>
  </header>

  <main class="container">
    <div class="product-grid">
      <div>
        <div class="gallery-main">
          <img src="{img_url}" alt="{clean_title}" />
        </div>
        <div class="gallery-notes" id="specs">
          <div class="note-box">
            <strong>Restored High-Res</strong>
            <span>Crisp, legible typography</span>
          </div>
          <div class="note-box">
            <strong>{fmt}</strong>
            <span>Built for study &amp; display</span>
          </div>
          <div class="note-box">
            <strong>30-Day Guarantee</strong>
            <span>Easy US returns</span>
          </div>
        </div>
      </div>

      <div>
        <div class="rating-row">
          <span class="stars">★★★★★</span>
          <span>4.9 out of 5 · Based on 418 verified orders</span>
        </div>
        <h1 class="product-title">{clean_title}</h1>
        <div class="byline">Original work by {author} · Restored Unabridged Edition</div>

        <div class="price-row">
          <span class="price-current" id="displayPrice">${base_price:.2f}</span>
          <span class="price-compare" id="displayCompare">${compare_price:.2f}</span>
          <span class="save-pill">Save 31% Today</span>
        </div>

        <p class="lead-copy">
          Painstakingly restored from original archival plates so every date, note, and cross-reference reads clearly at a glance. Designed for home libraries, homeschool tables, and serious independent study.
        </p>

        <div class="section-label">Choose Edition Package</div>
        <div class="tier-list">
          <div class="tier-item active" onclick="selectTier(0, {base_price:.2f}, {compare_price:.2f})">
            <div class="tier-left">
              <span class="radio-dot"></span>
              <div>
                <div class="tier-name">Single Standard Edition</div>
                <div class="tier-sub">{fmt}</div>
              </div>
            </div>
            <div class="tier-price">${base_price:.2f}</div>
          </div>

          <div class="tier-item" onclick="selectTier(1, {bundle2_price:.2f}, {round(base_price*2.4, 2):.2f})">
            <div class="tier-left">
              <span class="radio-dot"></span>
              <div>
                <div class="tier-name">Collector's Study Bundle (Most Popular)</div>
                <div class="tier-sub">2x Complete Copies + Free Bonus Reference Index</div>
              </div>
            </div>
            <div class="tier-price">${bundle2_price:.2f}</div>
          </div>

          <div class="tier-item" onclick="selectTier(2, {bundle3_price:.2f}, {round(base_price*3.4, 2):.2f})">
            <div class="tier-left">
              <span class="radio-dot"></span>
              <div>
                <div class="tier-name">Family &amp; Classroom Co-Op Pack (3 Copies)</div>
                <div class="tier-sub">Includes Free Priority US Shipping</div>
              </div>
            </div>
            <div class="tier-price">${bundle3_price:.2f}</div>
          </div>
        </div>

        <div class="section-label">Add Study Companions (Increases AOV)</div>
        <div class="bumps">
          <label class="bump-row">
            <span><input type="checkbox" id="bump1" onchange="updateTotal()" /> {bump1_label}</span>
            <strong>+${bump1_price:.2f}</strong>
          </label>
          <label class="bump-row">
            <span><input type="checkbox" id="bump2" onchange="updateTotal()" /> {bump2_label}</span>
            <strong>+${bump2_price:.2f}</strong>
          </label>
        </div>

        <button class="cta-btn" id="checkoutBtn" onclick="alert('Demo Checkout Ready — Total Order Value (AOV): $' + currentTotal.toFixed(2))">
          Add to Order — <span id="btnTotal">${base_price:.2f}</span>
        </button>
        <p class="ship-note">{shipping_line}</p>
      </div>
    </div>

    <section class="editorial-band" id="details">
      <div>
        <h3>Why Readers Seek Out This Edition</h3>
        <p>Cheap photocopies blur fine annotations and split diagrams across awkward seams. Our studio cleaned every plate by hand for sharp contrast and effortless reading.</p>
      </div>
      <div>
        <h3>Structured Visual Learning</h3>
        <p>Seeing the entire framework side-by-side connects ideas in minutes that would otherwise take dozens of scattered chapters to piece together.</p>
      </div>
      <div>
        <h3>Archival-Grade Presentation</h3>
        <p>Formatted specifically so parents, students, and practitioners can lay it flat on a desk, hang it on a study wall, or search instantly on a tablet.</p>
      </div>
    </section>

    <section class="reviews-section" id="reviews">
      <h2 style="font-size: 30px;">Notes from Verified Buyers</h2>
      <div class="reviews-grid">
        <div class="review-card">
          <div class="stars">★★★★★</div>
          <p>"Bought this for our homeschool history table and my 10- and 13-year-olds spend twenty minutes every morning tracing connections on their own. Print clarity is remarkable."</p>
          <div class="reviewer">Rebecca M., Austin TX <span class="verified">Verified Buyer</span></div>
        </div>
        <div class="review-card">
          <div class="stars">★★★★★</div>
          <p>"Added the digital PDF companion and walnut hanger at checkout. Worth every penny—arrived in six days well-packed with zero creases."</p>
          <div class="reviewer">Daniel K., Franklin TN <span class="verified">Verified Buyer</span></div>
        </div>
        <div class="review-card">
          <div class="stars">★★★★★</div>
          <p>"I had seen clips of this online for months. Having the full-scale restored chart in front of you is a completely different experience than squinting at a phone screen."</p>
          <div class="reviewer"> Mark H., Boise ID <span class="verified">Verified Buyer</span></div>
        </div>
      </div>
    </section>

    <div class="dev-banner">
      <span>Generated locally by <strong>Dropship Google Ads Hunter</strong> (Reference benchmark: {comp_domain})</span>
      <span>Category: {html.escape(niche)} · Target Search AOV: $50+</span>
    </div>
  </main>

  <script>
    let tierBase = {base_price:.2f};
    let currentTotal = {base_price:.2f};

    function selectTier(idx, price, compare) {{
      tierBase = price;
      document.querySelectorAll('.tier-item').forEach((el, i) => {{
        el.classList.toggle('active', i === idx);
      }});
      document.getElementById('displayCompare').textContent = '$' + compare.toFixed(2);
      updateTotal();
    }}

    function updateTotal() {{
      let total = tierBase;
      if (document.getElementById('bump1').checked) total += {bump1_price:.2f};
      if (document.getElementById('bump2').checked) total += {bump2_price:.2f};
      currentTotal = total;
      document.getElementById('displayPrice').textContent = '$' + total.toFixed(2);
      document.getElementById('btnTotal').textContent = '$' + total.toFixed(2);
    }}
  </script>
</body>
</html>
"""


def generate_local_store(candidate: dict, target_url: str = "", openai_key: str = "", anthropic_key: str = "") -> dict:
    """One-click pipeline: scrape competitor -> optional OpenAICRO -> Claude Opus 5.5 (if SDK+key present) or Studio Engine -> save local HTML."""
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    url_to_scrape = target_url.strip() or candidate.get("competitor_domain") or "adamsmapofhistory.com"
    scraped = inspect_competitor_store(url_to_scrape)

    slug = _slugify(candidate.get("slug") or candidate.get("title") or scraped.get("domain"))
    site_dir = OUTPUT_ROOT / slug
    site_dir.mkdir(parents=True, exist_ok=True)

    brief_md = dissect_with_openai_if_available(scraped, candidate, openai_key)
    (site_dir / "conversion_brief.md").write_text(brief_md, encoding="utf-8")

    engine_used = "Human Studio Editorial Engine (Offline Instant)"
    html_out = ""

    if anthropic_key or os.environ.get("ANTHROPIC_API_KEY"):
        try:
            from claude_web_builder import generate_storefront_html_with_claude

            html_out = generate_storefront_html_with_claude(brief_md, api_key=anthropic_key or None)
            engine_used = "Claude Opus 5.5 (Official Anthropic SDK)"
        except Exception as exc:
            engine_used = f"Studio Editorial Fallback (Claude SDK chưa kích hoạt: {exc})"

    if not html_out:
        html_out = _build_studio_local_html(candidate, scraped)

    index_path = site_dir / "index.html"
    index_path.write_text(html_out, encoding="utf-8")

    return {
        "slug": slug,
        "engine": engine_used,
        "local_file_path": str(index_path),
        "preview_url": f"/generated/{slug}/index.html",
        "brief_path": str(site_dir / "conversion_brief.md"),
        "scraped_domain": scraped.get("domain"),
    }
