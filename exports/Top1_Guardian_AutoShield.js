/**
 * ============================================================================
 * TOP 1 GUARDIAN & AUTO-SHIELD 24/7 — GOOGLE ADS SCRIPT (PLANMASTER V2)
 * Target Account: 384-322-8893 (adamshistory.us | Currency: SGD)
 * Schedule: Run Hourly via Tools -> Bulk Actions -> Scripts
 * ============================================================================
 * 1. Top-1 Impression Share Bid Guardian:
 *    - If SearchAbsoluteTopImpressionShare < 0.72, boosts keyword CPC +10%
 *      (strictly capped at SGD 1.80).
 *    - If SearchAbsoluteTopImpressionShare > 0.88, trims keyword CPC -8% to save ad spend.
 * 2. 24/7 Search Terms Auto-Shield (30-Day Lookback):
 *    - Scans SEARCH_QUERY_PERFORMANCE_REPORT for toxic tokens (free, pdf, download,
 *      john adams, addams family, mormon, lds, wikipedia, reddit, ebay) or queries
 *      spending > SGD 18.00 with 0 conversions, and auto-adds [Exact] negatives.
 * 3. Conversion Tag Health Watchdog:
 *    - Alerts immediately if account clicks >= 80 with 0 primary Purchase conversions.
 */

var CONFIG = {
  MAX_CPC_CAP_SGD: 1.80,
  MIN_CPC_FLOOR_SGD: 0.45,
  TARGET_ABS_TOP_IS: 0.72,
  HIGH_ABS_TOP_IS: 0.88,
  BID_BOOST_FACTOR: 1.10,
  BID_TRIM_FACTOR: 0.92,
  MAX_WASTE_SPEND_SGD: 18.00,
  TAG_ALERT_CLICK_THRESHOLD: 80,
  LOOKBACK_WINDOW: 'LAST_30_DAYS',
  TOXIC_TOKENS: [
    'free', 'pdf', 'download', 'printable', 'john adams', 'john quincy adams',
    'abigail adams', 'samuel adams', 'bryan adams', 'ansel adams', 'patch adams',
    'addams family', 'adams family', 'mormon', 'lds', 'wikipedia', 'wikimedia',
    'reddit', 'ebay', 'archive.org'
  ],
  PROTECTED_CORE_QUERIES: [
    'adams map of history', 'adams time chart', 'adams timechart',
    'adams time chart 3.0', 'adams time chart 2.0', 'adams chart of history',
    'adams synchronological chart', 'synchronological chart',
    'sebastian adams chart', 'bible timeline chart', 'biblical timeline chart'
  ]
};

function main() {
  Logger.log('=== [Top1_Guardian_AutoShield] Starting 24/7 Execution ===');
  checkConversionTagHealth();
  optimizeTop1KeywordBids();
  shieldToxicSearchTerms();
  Logger.log('=== [Top1_Guardian_AutoShield] Completed Cleanly ===');
}

function parsePercentage(rawVal) {
  if (rawVal === null || rawVal === undefined) return null;
  var s = String(rawVal).replace('%', '').replace('<', '').replace('>', '').trim();
  var num = parseFloat(s);
  if (isNaN(num)) return null;
  return num > 1.0 ? num / 100.0 : num;
}

function optimizeTop1KeywordBids() {
  var report = AdsApp.report(
    'SELECT Id, AdGroupId, Criteria, CpcBid, SearchAbsoluteTopImpressionShare, Clicks, Impressions ' +
    'FROM KEYWORDS_PERFORMANCE_REPORT ' +
    'WHERE Status = "ENABLED" AND AdGroupStatus = "ENABLED" AND CampaignStatus = "ENABLED" ' +
    'DURING ' + CONFIG.LOOKBACK_WINDOW
  );

  var rows = report.rows();
  var boosted = 0;
  var trimmed = 0;

  while (rows.hasNext()) {
    var row = rows.next();
    var absTopIs = parsePercentage(row['SearchAbsoluteTopImpressionShare']);
    if (absTopIs === null) continue;

    var currentBid = parseFloat(String(row['CpcBid']).replace(/[^0-9.]/g, ''));
    if (isNaN(currentBid) || currentBid <= 0) currentBid = 1.20;

    var kwIter = AdsApp.keywords()
      .withIds([[parseInt(row['AdGroupId'], 10), parseInt(row['Id'], 10)]])
      .get();
    if (!kwIter.hasNext()) continue;
    var keyword = kwIter.next();

    if (absTopIs < CONFIG.TARGET_ABS_TOP_IS && currentBid < CONFIG.MAX_CPC_CAP_SGD) {
      var newBid = Math.min(CONFIG.MAX_CPC_CAP_SGD, +(currentBid * CONFIG.BID_BOOST_FACTOR).toFixed(2));
      if (newBid > currentBid) {
        keyword.bidding().setCpc(newBid);
        boosted++;
        Logger.log('[BID +10%] ' + row['Criteria'] + ' | AbsTopIS=' + (absTopIs * 100).toFixed(1) + '% | SGD ' + currentBid + ' -> SGD ' + newBid);
      }
    } else if (absTopIs > CONFIG.HIGH_ABS_TOP_IS && currentBid > CONFIG.MIN_CPC_FLOOR_SGD) {
      var loweredBid = Math.max(CONFIG.MIN_CPC_FLOOR_SGD, +(currentBid * CONFIG.BID_TRIM_FACTOR).toFixed(2));
      if (loweredBid < currentBid) {
        keyword.bidding().setCpc(loweredBid);
        trimmed++;
        Logger.log('[BID -8%] ' + row['Criteria'] + ' | AbsTopIS=' + (absTopIs * 100).toFixed(1) + '% | SGD ' + currentBid + ' -> SGD ' + loweredBid);
      }
    }
  }
  Logger.log('[Top1 Bid Summary] Boosted: ' + boosted + ' | Trimmed: ' + trimmed);
}

function shieldToxicSearchTerms() {
  var campaignsByName = {};
  var campIter = AdsApp.campaigns().withCondition('Status = ENABLED').get();
  while (campIter.hasNext()) {
    var c = campIter.next();
    campaignsByName[c.getName()] = c;
  }

  var report = AdsApp.report(
    'SELECT Query, CampaignName, Clicks, Cost, Conversions ' +
    'FROM SEARCH_QUERY_PERFORMANCE_REPORT ' +
    'DURING ' + CONFIG.LOOKBACK_WINDOW
  );

  var rows = report.rows();
  var addedNegatives = 0;

  while (rows.hasNext()) {
    var row = rows.next();
    var query = String(row['Query'] || '').trim().toLowerCase();
    if (!query) continue;

    // Never block protected core buyer queries
    if (CONFIG.PROTECTED_CORE_QUERIES.indexOf(query) !== -1) continue;

    var cost = parseFloat(String(row['Cost']).replace(/[^0-9.]/g, '')) || 0.0;
    var conversions = parseFloat(String(row['Conversions']).replace(/[^0-9.]/g, '')) || 0.0;

    var hasToxicToken = false;
    for (var i = 0; i < CONFIG.TOXIC_TOKENS.length; i++) {
      if (query.indexOf(CONFIG.TOXIC_TOKENS[i]) !== -1) {
        hasToxicToken = true;
        break;
      }
    }

    var isWasteSpend = (cost > CONFIG.MAX_WASTE_SPEND_SGD && conversions === 0);

    if (hasToxicToken || isWasteSpend) {
      var camp = campaignsByName[row['CampaignName']];
      if (camp) {
        camp.createNegativeKeyword('[' + query + ']');
        addedNegatives++;
        Logger.log('[AUTO-NEGATIVE EXACT] [' + query + '] in ' + row['CampaignName'] + ' | Cost=SGD ' + cost.toFixed(2) + ' | Conv=' + conversions);
      }
    }
  }
  Logger.log('[Auto-Shield Summary] Added Exact Negatives: ' + addedNegatives);
}

function checkConversionTagHealth() {
  var stats = AdsApp.currentAccount().getStatsFor(CONFIG.LOOKBACK_WINDOW);
  var totalClicks = stats.getClicks();
  var totalConversions = stats.getConversions();

  if (totalClicks >= CONFIG.TAG_ALERT_CLICK_THRESHOLD && totalConversions === 0) {
    Logger.log(
      'URGENT ALERT [CONVERSION TAG HEALTH]: Account 384-322-8893 has ' + totalClicks +
      ' clicks with 0.00 primary Purchase conversions! Verify Shopify Custom Pixel ' +
      '(AW-18516703051/k_xHCL31t70cELv5kY9D) in Settings -> Customer events immediately.'
    );
  } else {
    Logger.log('[Conversion Health OK] Clicks=' + totalClicks + ' | Conversions=' + totalConversions);
  }
}
