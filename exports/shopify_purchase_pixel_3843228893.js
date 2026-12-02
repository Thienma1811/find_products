// ============================================================================
// SHOPIFY CUSTOM PIXEL (CHECKOUT EXTENSIBILITY) — ACCOUNT 384-322-8893
// Store: https://adamshistory.us | Google Tag: AW-18516703051
// Primary Purchase Label: AW-18516703051/k_xHCL31t70cELv5kY9D
// Legacy Backup Label:    AW-18516703051/OejJCLz_178dEMvuuf1E
// Paste into: Shopify Admin -> Settings -> Customer events -> Add custom pixel
// ============================================================================

const script = document.createElement('script');
script.setAttribute('src', 'https://www.googletagmanager.com/gtag/js?id=AW-18516703051');
script.setAttribute('async', '');
document.head.appendChild(script);

window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', 'AW-18516703051', { 'allow_enhanced_conversions': true });

analytics.subscribe('checkout_completed', (event) => {
  const checkout = event.data?.checkout;
  if (!checkout) return;

  const totalValue = parseFloat(checkout.totalPrice?.amount || 39.99);
  const currency = checkout.totalPrice?.currencyCode || 'USD';
  const orderId = String(checkout.order?.id || checkout.token || Date.now());

  if (checkout.email || checkout.phone) {
    gtag('set', 'user_data', {
      email: checkout.email || undefined,
      phone_number: checkout.phone || undefined
    });
  }

  // 1. Fire Primary Purchase Conversion Action on Account 384-322-8893
  gtag('event', 'conversion', {
    'send_to': 'AW-18516703051/k_xHCL31t70cELv5kY9D',
    'value': totalValue,
    'currency': currency,
    'transaction_id': orderId
  });

  // 2. Fire Legacy Purchase Label for backward continuity
  gtag('event', 'conversion', {
    'send_to': 'AW-18516703051/OejJCLz_178dEMvuuf1E',
    'value': totalValue,
    'currency': currency,
    'transaction_id': orderId
  });
});
