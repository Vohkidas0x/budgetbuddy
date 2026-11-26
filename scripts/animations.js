(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var cards = Array.prototype.slice.call(
    document.querySelectorAll(".custom-block, .featured-box")
  );
  var balanceNumbers = document.querySelectorAll(".custom-block-balance h2");

  function countUp(element) {
    if (element.dataset.countUpStarted) {
      return;
    }

    var originalText = element.textContent.trim();
    var match = originalText.match(/^([^\d]*)([\d,]+)(?:\.(\d+))?([^\d]*)$/);

    if (!match) {
      return;
    }

    var target = Number(match[2].replace(/,/g, "") + (match[3] ? "." + match[3] : ""));

    if (!Number.isFinite(target)) {
      return;
    }

    element.dataset.countUpStarted = "true";

    var decimals = match[3] ? match[3].length : 0;
    var formatter = new Intl.NumberFormat("en", {
      minimumFractionDigits: decimals,
      maximumFractionDigits: decimals
    });
    var startTime = null;
    var duration = 900;

    function update(timestamp) {
      if (startTime === null) {
        startTime = timestamp;
      }

      var progress = Math.min((timestamp - startTime) / duration, 1);
      var easedProgress = 1 - Math.pow(1 - progress, 3);
      var value = progress === 1 ? target : target * easedProgress;

      element.textContent = match[1] + formatter.format(value) + match[4];

      if (progress < 1) {
        window.requestAnimationFrame(update);
      } else {
        element.textContent = originalText;
      }
    }

    window.requestAnimationFrame(update);
  }

  function reveal(card) {
    card.classList.add("is-visible");

    if (!reduceMotion && card.classList.contains("custom-block-balance")) {
      var balance = card.querySelector("h2");
      if (balance) {
        countUp(balance);
      }
    }
  }

  cards.forEach(function (card) {
    card.classList.add("animate-on-scroll");
  });

  if (reduceMotion) {
    cards.forEach(reveal);
  } else if ("IntersectionObserver" in window) {
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          reveal(entry.target);
          observer.unobserve(entry.target);
        }
      });
    }, {
      threshold: 0.1,
      rootMargin: "0px 0px -24px 0px"
    });

    cards.forEach(function (card) {
      observer.observe(card);
    });
  } else {
    cards.forEach(reveal);
  }

  if (reduceMotion) {
    return;
  }

  document.addEventListener("click", function (event) {
    var anchor = event.target.closest("a[href]");

    if (
      !anchor ||
      event.defaultPrevented ||
      event.button !== 0 ||
      event.metaKey ||
      event.ctrlKey ||
      event.shiftKey ||
      event.altKey ||
      anchor.hasAttribute("download") ||
      (anchor.target && anchor.target !== "_self") ||
      anchor.closest("#sidebarMenu")
    ) {
      return;
    }

    var destination = new URL(anchor.href, window.location.href);
    var sameOrigin = destination.origin === window.location.origin ||
      (window.location.protocol === "file:" &&
        destination.protocol === "file:" &&
        destination.host === window.location.host);

    if (!sameOrigin || destination.pathname === window.location.pathname) {
      return;
    }

    event.preventDefault();
    document.body.classList.add("page-is-leaving");

    window.setTimeout(function () {
      window.location.assign(destination.href);
    }, 180);
  });
})();
