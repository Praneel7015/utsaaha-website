(() => {
  const siteRoot = location.hostname === "praneel7015.github.io" ? "/utsaaha-website" : "";
  const LINKS = [
    { href: `${siteRoot}/`, page: "home", label: "Home" },
    { href: `${siteRoot}/collections/`, page: "collections", label: "Collections" },
    { href: `${siteRoot}/apps/`, page: "apps", label: "Apps" },
    { href: `${siteRoot}/artisans/`, page: "artisans", label: "Artisans" },
    { href: `${siteRoot}/our-cause/`, page: "our-cause", label: "Our Cause" },
    { href: `${siteRoot}/exhibitions/`, page: "exhibitions", label: "Exhibitions" },
  ];

  const items = LINKS.map(
    ({ href, page, label }) => `<li><a href="${href}" data-page="${page}">${label}</a></li>`
  ).join("");

  const NAVIGATION_HTML = `
<header id="hdr">
  <nav class="container" aria-label="Main">
    <a class="logo" href="${siteRoot}/" aria-label="Utsaaha Lifestyle home">
      <img class="logo-image" src="${siteRoot}/assets/img/logo-clean.png" alt="Utsaaha Lifestyle" width="160" height="56" />
    </a>
    <ul class="nav-links">
      ${items}
      <li><a href="${siteRoot}/contact/" data-page="contact">Contact</a></li>
      <li><a class="nav-cta" href="https://play.google.com/store/apps/details?id=com.utsaahalifestyle.customer" target="_blank" rel="noopener noreferrer">Shop in app <span aria-hidden="true">↗</span></a></li>
    </ul>
    <button class="ham" id="hamBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobMenu">
      <span></span><span></span><span></span>
    </button>
  </nav>
</header>

<div class="mob-menu" id="mobMenu" aria-label="Mobile menu">
  <ul>
    ${items}
    <li><a href="${siteRoot}/contact/" data-page="contact">Contact</a></li>
  </ul>
  <div class="mob-menu-cta">
    <a class="btn btn-p" href="https://play.google.com/store/apps/details?id=com.utsaahalifestyle.customer" target="_blank" rel="noopener noreferrer">Shop in the app</a>
    <a class="btn btn-s" href="${siteRoot}/collections/">Browse collections</a>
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
