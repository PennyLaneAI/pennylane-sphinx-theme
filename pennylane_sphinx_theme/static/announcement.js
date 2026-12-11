/* PennyLane-only integration with the inherited Xanadu layout. */
(function () {
  "use strict";
  const banner = document.getElementById("pennylane-banner");
  if (!banner) return;

  const root = document.documentElement;
  const navbar = document.querySelector("nav.navbar") || document.querySelector("nav");
  const sessionKey = "hide-pennylane-banner";
  const expiry = Date.parse(banner.dataset.expiryDatetime || "");
  let dismissed = false;
  try {
    dismissed = sessionStorage.getItem(sessionKey) !== null;
  } catch (_) {
    // Storage can be unavailable; dismissal still works for the current page.
  }

  function updateLayout() {
    const navbarHeight = navbar ? navbar.getBoundingClientRect().bottom : 0;
    const height = banner.hidden ? 0 : banner.getBoundingClientRect().height;
    root.style.setProperty("--pl-navbar-height", navbarHeight + "px");
    root.style.setProperty("--pl-banner-height", height + "px");
    root.classList.toggle("pl-banner-visible", height > 0);
  }

  function hideBanner() {
    banner.hidden = true;
    updateLayout();
  }

  banner.querySelector("button").addEventListener("click", function () {
    try {
      sessionStorage.setItem(sessionKey, JSON.stringify(true));
    } catch (_) {
      // Do not prevent dismissal when storage is blocked.
    }
    hideBanner();
  });

  banner.hidden = dismissed || (Number.isFinite(expiry) && Date.now() >= expiry);
  updateLayout();
  if (typeof ResizeObserver !== "undefined") {
    const observer = new ResizeObserver(updateLayout);
    observer.observe(banner);
    if (navbar) observer.observe(navbar);
  }
  window.addEventListener("resize", updateLayout);

  // Hide an expired campaign even on a page left open across its deadline.
  function scheduleExpiry() {
    if (banner.hidden || !Number.isFinite(expiry)) return;
    const remaining = expiry - Date.now();
    if (remaining <= 0) {
      hideBanner();
    } else {
      window.setTimeout(scheduleExpiry, Math.min(remaining, 2147483647));
    }
  }
  scheduleExpiry();

  // The inherited fragment handler calls this global after MathJax settles.
  // Account for both fixed elements without changing the parent theme.
  const inheritedScroll = window.scrollToElement;
  window.scrollToElement = function (element) {
    if (banner.hidden && typeof inheritedScroll === "function") {
      inheritedScroll(element);
      return;
    }
    function scroll() {
      window.setTimeout(function () {
        const bottom = banner.hidden
          ? (navbar ? navbar.getBoundingClientRect().bottom : 0)
          : banner.getBoundingClientRect().bottom;
        window.scrollTo(0, window.scrollY + element.getBoundingClientRect().top - bottom);
      }, 0);
    }
    if (window.MathJax && window.MathJax.Hub) {
      window.MathJax.Hub.Queue(scroll);
    } else {
      scroll();
    }
  };
})();
