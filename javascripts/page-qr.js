(function () {
  "use strict";

  function renderPageQrCodes() {
    document.querySelectorAll(".page-qr-code[data-page-url]").forEach(function (element) {
      if (element.dataset.qrRendered === "true") return;
      if (typeof QRCode === "undefined") return;

      var pageUrl = element.dataset.pageUrl;
      new QRCode(element, {
        text: pageUrl,
        width: 144,
        height: 144,
        colorDark: "#172033",
        colorLight: "#ffffff",
        correctLevel: QRCode.CorrectLevel.M
      });
      element.dataset.qrRendered = "true";
    });
  }

  // MkDocs Material emits document$ after initial load and each instant navigation.
  if (typeof document$ !== "undefined") {
    document$.subscribe(function () {
      window.requestAnimationFrame(renderPageQrCodes);
    });
  } else {
    document.addEventListener("DOMContentLoaded", renderPageQrCodes);
  }
})();
