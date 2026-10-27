(() => {
  // PLACEHOLDER contact details: replace once the client confirms them.
  // Also update contact.html and the JSON-LD in index.html.
  const CONTACT = {
    email: "hello@utsaha.example",
    phone: "+91 90000 00000",
    phoneHref: "+919000000000",
    whatsapp: "919000000000",
    city: "Bengaluru, Karnataka",
  };

  const FOOTER_HTML = `
<footer>
  <div class="container">
    <div class="ft-grid">
      <div class="ft-brand">
        <a class="logo" href="index.html" aria-label="Utsaha home">
          <img class="logo-image" src="assets/img/logo-mark.svg" alt="" width="40" height="40" loading="lazy" />
          <span class="logo-text">Utsaha</span>
        </a>
        <p>Handmade ethnic wear and home-made goodness, made by women and small-town makers. Every purchase helps a child go to school.</p>
        <div class="ft-socials">
          <a class="soc-btn" href="#" aria-label="Utsaha on Instagram">
            <img src="assets/img/icons/instagram-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
          <a class="soc-btn" href="#" aria-label="Utsaha on Facebook">
            <img src="assets/img/icons/facebook-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
          <a class="soc-btn" href="#" aria-label="Utsaha on YouTube">
            <img src="assets/img/icons/youtube-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
          <a class="soc-btn" href="https://wa.me/${CONTACT.whatsapp}" aria-label="Chat with Utsaha on WhatsApp" target="_blank" rel="noopener noreferrer">
            <img src="assets/img/icons/whatsapp-svgrepo-com.svg" alt="" width="16" height="16" loading="lazy" />
          </a>
        </div>
      </div>

      <div class="ft-col">
        <h2>Explore</h2>
        <ul class="ft-links">
          <li><a href="index.html">Home</a></li>
          <li><a href="our-cause.html">Our Cause</a></li>
          <li><a href="exhibitions.html">Exhibitions</a></li>
          <li><a href="contact.html">Contact</a></li>
        </ul>
      </div>

      <div class="ft-col">
        <h2>Shop</h2>
        <ul class="ft-links">
          <li><a href="lifestyle.html#collections">Women's Kurtis</a></li>
          <li><a href="lifestyle.html#collections">Men's Kurtas</a></li>
          <li><a href="lifestyle.html#collections">Kids' Wear</a></li>
          <li><a href="good-food-lab.html#products">Good Food Lab</a></li>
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

    <div class="ft-bottom">
      <p>&copy; <span data-year>2026</span> Utsaha. All rights reserved.</p>
      <p>Part of the Sanmargaha family.</p>
    </div>
  </div>
</footer>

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
