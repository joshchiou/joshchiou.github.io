// Cocktail photo gallery (_projects/fun_cocktails.md).
window.addEventListener("load", function () {
  if (typeof Swiper !== "undefined") {
    new Swiper(".cocktail-gallery-swiper", {
      slidesPerView: 1,
      pagination: { el: ".cocktail-gallery-swiper .swiper-pagination", clickable: true },
      navigation: {
        nextEl: ".cocktail-gallery-swiper .swiper-button-next",
        prevEl: ".cocktail-gallery-swiper .swiper-button-prev",
      },
      keyboard: { enabled: true },
      a11y: { enabled: true },
      autoHeight: true,
    });
  }
});
