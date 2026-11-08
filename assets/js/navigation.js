(() => {
  const LINKS = [
    { href: "/", page: "home", label: "Home" },
    { href: "/collections/", page: "collections", label: "Collections" },
    { href: "/artisans/", page: "artisans", label: "Artisans" },
    { href: "/our-cause/", page: "our-cause", label: "Our Cause" },
    { href: "/exhibitions/", page: "exhibitions", label: "Exhibitions" },
  ];

  const items = LINKS.map(
    ({ href, page, label }) => `<li><a href="${href}" data-page="${page}">${label}</a></li>`
  ).join("");

  const NAVIGATION_HTML = `
<header id="hdr">
  <nav class="container" aria-label="Main">
    <a class="logo" href="/" aria-label="Utsaaha Lifestyle home">
      <img class="logo-image" src="assets/img/logo-clean.png" alt="Utsaaha Lifestyle" width="160" height="56" />
    </a>
    <ul class="nav-links">
      ${items}
      <li><a class="nav-cta" href="/contact/" data-page="contact">Contact</a></li>
    </ul>
    <button class="ham" id="hamBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobMenu">
      <span></span><span></span><span></span>
    </button>
  </nav>
</header>

<div class="mob-menu" id="mobMenu" aria-label="Mobile menu">
  <ul>
    ${items}
    <li><a href="/contact/" data-page="contact">Contact</a></li>
  </ul>
  <div class="mob-menu-cta">
    <a class="btn btn-p" href="/collections/">Explore Collections</a>
    <a class="btn btn-s" href="/artisans/">Meet the Artisans</a>
  </div>
</div>
`;

  const mountNavigation = () => {
    const target = document.querySelector("#site-navigation");
    if (!target) return;
    target.innerHTML = NAVIGATION_HTML;
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mountNavigation);
  } else {
    mountNavigation();
  }
})();
