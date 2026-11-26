(function () {
  "use strict";

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var feedbackTimer;

  function showFeedback(message) {
    var feedback = document.querySelector(".site-feedback");

    if (!feedback) {
      feedback = document.createElement("div");
      feedback.className = "site-feedback";
      feedback.setAttribute("role", "status");
      feedback.setAttribute("aria-live", "polite");
      document.body.appendChild(feedback);
    }

    feedback.textContent = message;
    feedback.classList.add("is-visible");
    window.clearTimeout(feedbackTimer);
    feedbackTimer = window.setTimeout(function () {
      feedback.classList.remove("is-visible");
    }, 3500);
  }

  document.querySelectorAll("form[data-site-search]").forEach(function (form) {
    var input = form.querySelector('input[name="search"]');
    var status = document.createElement("span");

    status.className = "visually-hidden";
    status.setAttribute("role", "status");
    status.setAttribute("aria-live", "polite");
    form.appendChild(status);

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var query = input.value.trim().toLocaleLowerCase();

      document.querySelectorAll(".search-result-highlight").forEach(function (item) {
        item.classList.remove("search-result-highlight");
      });

      if (!query) {
        status.textContent = "Enter a search term.";
        input.focus();
        return;
      }

      var candidates = Array.prototype.slice.call(
        document.querySelectorAll(
          "main h1, main h2, main h3, main h4, main h5, main h6, main p, main td, main th, main small, main strong, main a, main label"
        )
      );
      var match = candidates.find(function (item) {
        return item.textContent.toLocaleLowerCase().indexOf(query) !== -1;
      });

      if (!match) {
        status.textContent = "No matches for " + input.value.trim() + " on this page.";
        return;
      }

      match.classList.add("search-result-highlight");
      match.scrollIntoView({
        behavior: reduceMotion ? "auto" : "smooth",
        block: "center"
      });
      status.textContent = "Found a match for " + input.value.trim() + ".";
    });
  });

  var demoMessages = {
    "add-money": "Adding money is a demo action; your balance was not changed.",
    "scan-receipt": "Receipt scanning is not connected in this demo.",
    send: "Transfers are not connected in this demo.",
    request: "Payment requests are not connected in this demo."
  };

  document.querySelectorAll("[data-demo-action]").forEach(function (button) {
    button.addEventListener("click", function () {
      showFeedback(demoMessages[button.dataset.demoAction]);
    });
  });

  document.querySelectorAll("form.demo-form").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      event.preventDefault();
      var messages = {
        profile: "Profile changes are not saved; this is a demo.",
        password: "Password changes are not saved; this is a demo.",
        notification: "Notification preferences are not saved; this is a demo."
      };

      showFeedback(messages[form.dataset.demoForm]);
    });

    form.querySelectorAll('button[type="button"]').forEach(function (button) {
      if (button.textContent.trim() !== "Reset") {
        return;
      }

      button.addEventListener("click", function () {
        form.reset();
        showFeedback("Form fields have been reset.");
      });
    });
  });
})();
