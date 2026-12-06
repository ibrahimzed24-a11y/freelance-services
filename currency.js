(function () {
  var KEY = 'zs-cur';
  var CUR = ['USD', 'EGP', 'SAR', 'AED', 'EUR', 'GBP'];
  var AR = document.documentElement.lang === 'ar';
  var L = AR
    ? { title: 'الأسعار بعملتك (تقريبية)', pick: 'العملة', note: 'تقريبي. الدفع بالدولار الأمريكي (USD).', upd: 'آخر تحديث للأسعار', tbc: 'غير متاح بعد', pkgs: [['Start', 'ستارت'], ['Found', 'فاوند'], ['Complete', 'الكاملة']] }
    : { title: 'Approximate prices in your currency', pick: 'Currency', note: 'Approximate. The payment is in USD.', upd: 'Rates last updated', tbc: 'rate to be confirmed', pkgs: [['Start', 'Start'], ['Found', 'Found'], ['Complete', 'Complete']] };
  var PRICES = { Start: 290, Found: 490, Complete: 199 };

  function regionDefault() {
    var saved = null;
    try { saved = localStorage.getItem(KEY); } catch (e) {}
    if (CUR.indexOf(saved) > -1) return saved;
    var lang = (navigator.language || '').toLowerCase();
    if (/-eg$/.test(lang)) return 'EGP';
    if (/-sa$/.test(lang)) return 'SAR';
    if (/-ae$/.test(lang)) return 'AED';
    if (/-gb$/.test(lang)) return 'GBP';
    return 'USD';
  }

  function fmt(v, cur) {
    try { return new Intl.NumberFormat(AR ? 'ar' : 'en', { maximumFractionDigits: 0 }).format(v) + ' ' + cur; } catch (e) { return Math.round(v) + ' ' + cur; }
  }

  function render(data, box) {
    var sel = box.querySelector('select');
    var out = box.querySelector('.fx-out');
    var cur = sel.value;
    var rate = data.rates[cur];
    var html = '';
    L.pkgs.forEach(function (p) {
      var usd = PRICES[p[0]];
      var line = cur === 'USD' ? '$' + usd : (rate ? '≈ ' + fmt(usd * rate, cur) : L.tbc);
      html += '<li><b>' + p[1] + '</b> <span>' + line + '</span></li>';
    });
    out.innerHTML = html;
    box.querySelector('.fx-date').textContent = data.updated;
    try { localStorage.setItem(KEY, cur); } catch (e) {}
  }

  function init() {
    var box = document.querySelector('[data-currency]');
    if (!box) return;
    var st = document.createElement('style');
    st.textContent = '.fx{margin:28px auto;max-width:760px;padding:0 16px}.fx select{margin-left:8px;padding:6px 10px;border-radius:8px;border:1px solid #ccc;font:inherit}.fx-out{list-style:none;padding:0;display:flex;gap:12px;flex-wrap:wrap;margin:14px 0}.fx-out li{border:1px solid #ddd;border-radius:10px;padding:10px 14px;min-width:150px}.fx-out li span{display:block}.fx .note{font-size:14px;opacity:.8}';
    document.head.appendChild(st);
    fetch('/rates.json', { cache: 'no-cache' }).then(function (r) { return r.json(); }).then(function (data) {
      var sel = box.querySelector('select');
      CUR.forEach(function (c) {
        var o = document.createElement('option');
        o.value = c; o.textContent = c + (data.rates[c] || c === 'USD' ? '' : ' (' + L.tbc + ')');
        sel.appendChild(o);
      });
      sel.value = regionDefault();
      sel.addEventListener('change', function () { render(data, box); });
      render(data, box);
    }).catch(function () { box.hidden = true; });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
