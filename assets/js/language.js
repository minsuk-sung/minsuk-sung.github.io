(function () {
  "use strict";

  var root = document.documentElement;
  var storageKey = "minsuksung-language";

  function supported(language) {
    return language === "en" || language === "ko";
  }

  function savedLanguage() {
    try {
      return window.localStorage.getItem(storageKey);
    } catch (error) {
      return null;
    }
  }

  function initialLanguage() {
    var requested = new URL(window.location.href).searchParams.get("lang");
    if (supported(requested)) return requested;
    var saved = savedLanguage();
    if (supported(saved)) return saved;
    var browserLanguage = (navigator.languages || [navigator.language])[0] || "en";
    return /^ko\b/i.test(browserLanguage) ? "ko" : "en";
  }

  function setDocumentLanguage(language) {
    root.setAttribute("data-site-language", language);
    root.lang = language;
  }

  // Runs in the head so the correct language is visible on the first paint.
  setDocumentLanguage(initialLanguage());

  function localizeLink(link, language) {
    var href = link.getAttribute("href");
    if (!href || href.charAt(0) === "#") return;
    var destination = new URL(href, window.location.href);
    if (destination.origin !== window.location.origin || !/\/$|\.html$/.test(destination.pathname)) return;
    destination.searchParams.set("lang", language);
    link.setAttribute("href", destination.pathname + destination.search + destination.hash);
  }

  function updateInterface(language) {
    document.querySelectorAll("[data-set-language]").forEach(function (button) {
      button.setAttribute("aria-pressed", String(button.dataset.setLanguage === language));
    });
    ["aria-label", "placeholder"].forEach(function (attribute) {
      document.querySelectorAll("[data-" + attribute + "-en]").forEach(function (element) {
        element.setAttribute(attribute, element.getAttribute("data-" + attribute + "-" + language));
      });
    });
    if (document.body.dataset.titleEn) {
      document.title = document.body.getAttribute("data-title-" + language);
    }
    // Preserve preference in links as well, including browsers that block storage.
    document.querySelectorAll("a[href]").forEach(function (link) {
      localizeLink(link, language);
    });
    root.setAttribute("data-language-ready", "true");
  }

  function remember(language) {
    try {
      window.localStorage.setItem(storageKey, language);
    } catch (error) {
      // URL parameters still carry the preference between pages.
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    var language = root.getAttribute("data-site-language");
    remember(language);
    updateInterface(language);
    // Search results arrive after initialization and use the same native links.
    ["click", "auxclick", "contextmenu"].forEach(function (eventType) {
      document.addEventListener(eventType, function (event) {
        var link = event.target.closest && event.target.closest("a[href]");
        if (link) localizeLink(link, root.getAttribute("data-site-language"));
      }, true);
    });
    document.querySelectorAll("[data-set-language]").forEach(function (button) {
      button.addEventListener("click", function () {
        var selected = button.dataset.setLanguage;
        if (!supported(selected)) return;
        setDocumentLanguage(selected);
        remember(selected);
        updateInterface(selected);
        var address = new URL(window.location.href);
        address.searchParams.set("lang", selected);
        window.history.replaceState(null, "", address.pathname + address.search + address.hash);
      });
    });
  });
}());
