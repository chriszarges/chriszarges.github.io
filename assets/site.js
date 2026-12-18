// Projects list, rack-unit snapping, and the copy-email button.
// The featured repos and hidden list come from content.py, written into the page by build.py.
(function () {
  var config = JSON.parse(document.getElementById("site-data").textContent);
  var featured = config.featured;
  var hidden = config.hidden.map(function (n) { return n.toLowerCase(); });
  var grid = document.getElementById("repos");

  function esc(s) {
    return String(s || "").replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  // Screenshots under a card. Each opens full size, unless the whole card is already a link.
  function shots(r) {
    if (!r.shots || !r.shots.length) return "";
    return '<div class="shots">' + r.shots.map(function (s) {
      var img = '<img src="' + esc(s.src) + '" alt="' + esc(s.alt) + '" loading="lazy" decoding="async">';
      if (!r.url) img = '<a href="' + esc(s.src) + '" target="_blank" rel="noopener">' + img + '</a>';
      return '<figure>' + img + '<figcaption>' + esc(s.caption) + '</figcaption></figure>';
    }).join("") + '</div>';
  }
  function card(r) {
    var tags = (r.tags || []).map(function (t) { return '<span class="chip">' + esc(t) + '</span>'; }).join("");
    var inner = '<div class="top"><span>' + esc(r.kind || "Repository") + '</span>' +
      (r.language ? '<span class="lang">' + esc(r.language) + '</span>' : '') + '</div>' +
      '<h3>' + esc(r.name) + '</h3>' +
      '<p>' + esc(r.description || "No description yet.") + '</p>' +
      (tags ? '<div class="tags">' + tags + '</div>' : '') +
      shots(r);
    // Projects without a link (like ones not public yet) render as plain cards.
    // Pages on this site (relative links) open in the same tab; external links open a new one.
    var newTab = /^https?:/.test(r.url || "") ? ' target="_blank" rel="noopener"' : '';
    return r.url
      ? '<a class="repo" href="' + esc(r.url) + '"' + newTab + '>' + inner + '</a>'
      : '<div class="repo static">' + inner + '</div>';
  }
  var next = '<div class="repo next"><div class="top"><span>Up next</span></div><h3>More labs coming</h3>' +
    '<p>New coursework and home-lab projects from the Technical Support Engineering program will show up here.</p></div>';
  function render(list) { grid.innerHTML = list.map(card).join("") + next; snap(); }

  // Rack units: every section is stretched to a whole number of units (1U = 1.75rem), so its
  // bottom rule lands on a rail tick, and its label shows how many units it takes.
  function snap() {
    var u = parseFloat(getComputedStyle(document.documentElement).fontSize) * 1.75;
    var slots = Array.prototype.slice.call(document.querySelectorAll(".nav, .unit"));
    slots.forEach(function (el) { el.style.minHeight = ""; });
    var heights = slots.map(function (el) { return el.getBoundingClientRect().height; });
    slots.forEach(function (el, i) {
      var units = Math.ceil(heights[i] / u - 0.01);
      el.style.minHeight = units * u + "px";
      var count = el.querySelector(".plate .u");
      if (count) count.textContent = units + "U";
    });
  }
  var snapTimer;
  window.addEventListener("resize", function () { clearTimeout(snapTimer); snapTimer = setTimeout(snap, 120); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(snap);
  Array.prototype.forEach.call(document.images, function (img) { if (!img.complete) img.addEventListener("load", snap); });
  render(featured);

  // On the live site, pull any new public repos from GitHub automatically.
  if (/github\.io$/.test(location.hostname)) {
    fetch("https://api.github.com/users/" + config.github + "/repos?sort=pushed&per_page=30")
      .then(function (res) { return res.ok ? res.json() : []; })
      .then(function (repos) {
        var known = featured.map(function (f) { return f.name.toLowerCase(); });
        var extra = repos.filter(function (r) {
          var n = r.name.toLowerCase();
          return !r.fork && !r.archived && known.indexOf(n) < 0 && hidden.indexOf(n) < 0;
        }).map(function (r) {
          return { name: r.name, url: r.html_url, language: r.language, description: r.description, kind: "Repository" };
        });
        render(featured.concat(extra));
      })
      .catch(function () {});
  }

  var btn = document.getElementById("copy-email");
  var email = document.getElementById("email");
  if (btn && email) {
    btn.addEventListener("click", function () {
      function selectIt() {
        var range = document.createRange();
        range.selectNodeContents(email);
        var sel = window.getSelection();
        sel.removeAllRanges();
        sel.addRange(range);
        btn.textContent = "Selected";
      }
      try {
        navigator.clipboard.writeText(email.textContent).then(function () { btn.textContent = "Copied"; }, selectIt);
      } catch (e) { selectIt(); }
      setTimeout(function () { btn.textContent = "Copy"; }, 2000);
    });
  }
  document.getElementById("year").textContent = new Date().getFullYear();
})();
