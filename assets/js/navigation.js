(() => {
  const LINKS = [
    { href: "index.html", page: "home", label: "Home" },
    { href: "lifestyle.html", page: "lifestyle", label: "Lifestyle" },
    { href: "good-food-lab.html", page: "good-food-lab", label: "Good Food Lab" },
    { href: "our-cause.html", page: "our-cause", label: "Our Cause" },
    { href: "exhibitions.html", page: "exhibitions", label: "Exhibitions" },
  ];

  const items = LINKS.map(
    ({ href, page, label }) => `<li><a href="${href}" data-page="${page}">${label}</a></li>`
  ).join("");

  const NAVIGATION_HTML = `
<header id="hdr">
  <nav class="container" aria-label="Main">
    <a class="logo" href="index.html" aria-label="Utsaha home">
      <img class="logo-image" src="assets/img/logo-mark.svg" alt="" width="40" height="40" />
      <span class="logo-text">Utsaha</span>
    </a>
    <ul class="nav-links">
      ${items}
      <li><a class="nav-cta" href="contact.html" data-page="contact">Contact</a></li>
    </ul>
    <button class="ham" id="hamBtn" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="mobMenu">
      <span></span><span></span><span></span>
    </button>
  </nav>
</header>

<div class="mob-menu" id="mobMenu" aria-label="Mobile menu">
  <ul>
    ${items}
    <li><a href="contact.html" data-page="contact">Contact</a></li>
  </ul>
  <div class="mob-menu-cta">
    <a class="btn btn-p" href="lifestyle.html">Shop Lifestyle</a>
    <a class="btn btn-s" href="good-food-lab.html">Visit Good Food Lab</a>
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
