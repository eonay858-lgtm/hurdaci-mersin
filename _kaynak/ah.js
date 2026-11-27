(function () {
  var d = document.querySelector('.ah-menu-dugme'), m = document.getElementById('ah-menu');
  if (d && m) {
    d.addEventListener('click', function () {
      var a = m.classList.toggle('acik');
      d.setAttribute('aria-expanded', a ? 'true' : 'false');
    });
    m.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') { m.classList.remove('acik'); d.setAttribute('aria-expanded', 'false'); }
    });
  }
  // Ölçüm: arama / WhatsApp tıklamaları GTM'e olay olarak gider
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('[data-olay]');
    if (!a) return;
    window.dataLayer = window.dataLayer || [];
    window.dataLayer.push({ event: a.getAttribute('data-olay'), konum: location.pathname });
  });
})();
