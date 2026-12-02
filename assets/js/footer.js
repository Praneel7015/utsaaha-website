(() => {
  const siteRoot = location.hostname === "praneel7015.github.io" ? "/utsaaha-website" : "";
  // PLACEHOLDER contact details: replace once the client confirms them.
  // Also update /contact/ and the JSON-LD in /.
  const CONTACT = {
    email: "hello@utsaaha.example",
    phone: "+91 90000 00000",
    phoneHref: "+919000000000",
    whatsapp: "919000000000",
    city: "Bengaluru, Karnataka",
  };

  // PLACEHOLDER: the sister site's real domain.
  const GOOD_FOOD_LAB_URL = "https://goodfoodlab.utsaaha.example/";

  // Prefilled first message for the floating WhatsApp button.
  const WA_GREETING = "Hello Utsaaha Lifestyle, I'd like to know more.";

  const FOOTER_HTML = `
<footer>
  <div class="container">
    <div class="ft-grid">
      <div class="ft-brand">
        <a class="logo" href="${siteRoot}/" aria-label="Utsaaha Lifestyle home">
          <span class="footer-logo-surface">
            <img class="logo-image" src="${siteRoot}/assets/img/logo-clean.png" alt="Utsaaha Lifestyle" width="160" height="56" loading="lazy" />
          </span>
        </a>
        <p>Everyday ethnic wear in sustainable cotton and heritage prints, stitched by women we trained, and handmade treasures from women artisans at home. Every purchase helps two children learn.</p>
        <div class="ft-socials">
          <a class="soc-btn" href="#" aria-label="Utsaaha on Instagram">
            <img src="${siteRoot}/assets/img/icons/instagram-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
          <a class="soc-btn" href="#" aria-label="Utsaaha on Facebook">
            <img src="${siteRoot}/assets/img/icons/facebook-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
          <a class="soc-btn" href="#" aria-label="Utsaaha on YouTube">
            <img src="${siteRoot}/assets/img/icons/youtube-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
          <a class="soc-btn" href="https://wa.me/${CONTACT.whatsapp}" aria-label="Chat with Utsaaha on WhatsApp" target="_blank" rel="noopener noreferrer">
            <img src="${siteRoot}/assets/img/icons/whatsapp-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
        </div>
      </div>

      <div class="ft-col">
        <h2>Explore</h2>
        <ul class="ft-links">
          <li><a href="${siteRoot}/">Home</a></li>
          <li><a href="${siteRoot}/artisans/">Our Artisans</a></li>
          <li><a href="${siteRoot}/our-cause/">Our Cause</a></li>
          <li><a href="${siteRoot}/exhibitions/">Exhibitions</a></li>
          <li><a href="${siteRoot}/contact/">Contact</a></li>
        </ul>
      </div>

      <div class="ft-col">
        <h2>Shop</h2>
        <ul class="ft-links">
          <li><a href="${siteRoot}/apps/">All Utsaaha apps</a></li>
          <li><a href="https://play.google.com/store/apps/details?id=com.utsaahalifestyle.customer" target="_blank" rel="noopener noreferrer">Customer app ↗</a></li>
          <li><a href="https://play.google.com/store/apps/details?id=com.utsaahalifestyle.delivery" target="_blank" rel="noopener noreferrer">Delivery partner app ↗</a></li>
          <li><a href="https://play.google.com/store/apps/details?id=com.utsaahalifestyle.seller" target="_blank" rel="noopener noreferrer">Seller app ↗</a></li>
          <li><a href="${siteRoot}/collections/#range">Women's Kurtis</a></li>
          <li><a href="${siteRoot}/collections/#range">Men's Kurtas</a></li>
          <li><a href="${siteRoot}/collections/#range">Girls' Wear</a></li>
          <li><a href="${siteRoot}/collections/#range">Boys' Wear</a></li>
          <li><a href="${siteRoot}/collections/#range">Pet Jackets</a></li>
          <li><a href="${siteRoot}/artisans/#crafts">Artisan Pieces</a></li>
        </ul>
      </div>

      <div class="ft-col">
        <h2>Contact</h2>
        <ul class="ft-links">
          <li><a href="mailto:${CONTACT.email}">${CONTACT.email}</a></li>
          <li><a href="tel:${CONTACT.phoneHref}">${CONTACT.phone}</a></li>
          <li><a href="https://wa.me/${CONTACT.whatsapp}" target="_blank" rel="noopener noreferrer">Chat on WhatsApp</a></li>
          <li>${CONTACT.city}</li>
        </ul>
      </div>
    </div>

    <div class="ft-sister">
      <p>Our sister brand <a href="${GOOD_FOOD_LAB_URL}" target="_blank" rel="noopener">Utsaaha – The Good Food Lab</a>: home-made chutney pudis, papads and more from women home makers.</p>
    </div>

    <div class="ft-bottom">
      <p>&copy; <span data-year>2026</span> Utsaaha Lifestyle. All rights reserved.</p>
      <p>A part of Sankalp.</p>
      <p class="ft-credit">Made by <a href="https://praneel.sindhole.com/contact" target="_blank" rel="noopener noreferrer">Praneel S</a></p>
    </div>
  </div>
</footer>

<!-- Floating call + WhatsApp buttons on every page (as on Vishwanathguruji and astro-site). -->
<div class="fab" role="group" aria-label="Call or WhatsApp us">
  <a class="fab-btn fab-call" href="tel:${CONTACT.phoneHref}" aria-label="Call us">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2Z" /></svg>
    <span class="fab-tip" aria-hidden="true">Call us</span>
  </a>
  <a class="fab-btn fab-wa" href="https://wa.me/${CONTACT.whatsapp}?text=${encodeURIComponent(WA_GREETING)}" target="_blank" rel="noopener noreferrer" aria-label="Chat with us on WhatsApp">
    <span class="fab-ring" aria-hidden="true"></span>
    <img src="${siteRoot}/assets/img/icons/whatsapp-svgrepo-com.svg" alt="" width="28" height="28" />
    <span class="fab-tip" aria-hidden="true">Chat on WhatsApp</span>
  </a>
</div>

<button class="to-top" id="toTop" type="button" aria-label="Back to top">
  <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" /></svg>
</button>
`;

  const mountFooter = () => {
    const target = document.querySelector("#site-footer");
    if (!target) return;
    target.innerHTML = FOOTER_HTML;
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mountFooter);
  } else {
    mountFooter();
  }
})();
