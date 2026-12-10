(() => {
  const qs = (selector, root = document) => root.querySelector(selector);
  const qsa = (selector, root = document) => Array.from(root.querySelectorAll(selector));

  const initHeaderScroll = () => {
    const header = qs("#hdr");
    if (!header) return;

    const onScroll = () => {
      header.classList.toggle("sc", globalThis.scrollY > 20);
    };

    onScroll();
    globalThis.addEventListener("scroll", onScroll, { passive: true });
  };

  const initNavActive = () => {
    const page = document.body.dataset.page;
    if (!page) return;

    qsa("[data-page]").forEach((link) => {
      const isActive = link.dataset.page === page;
      link.classList.toggle("active", isActive);
      if (isActive) link.setAttribute("aria-current", "page");
    });
  };

  const initMobileMenu = () => {
    const menu = qs("#mobMenu");
    const btn = qs("#hamBtn");
    if (!menu || !btn) return;

    const setOpen = (isOpen) => {
      menu.classList.toggle("open", isOpen);
      btn.classList.toggle("open", isOpen);
      btn.setAttribute("aria-expanded", isOpen ? "true" : "false");
      btn.setAttribute("aria-label", isOpen ? "Close menu" : "Open menu");
      document.body.style.overflow = isOpen ? "hidden" : "";
    };

    btn.addEventListener("click", () => {
      setOpen(!menu.classList.contains("open"));
    });

    qsa("a", menu).forEach((link) => {
      link.addEventListener("click", () => setOpen(false));
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") {
        setOpen(false);
      }
    });

    // Close the drawer if the window grows past the mobile breakpoint.
    globalThis.matchMedia("(min-width: 921px)").addEventListener("change", (event) => {
      if (event.matches) setOpen(false);
    });
  };

  const initReveal = () => {
    const elements = qsa(".rv");
    if (!elements.length) return;

    if (!("IntersectionObserver" in globalThis)) {
      elements.forEach((el) => el.classList.add("vis"));
      return;
    }

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("vis");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );

    elements.forEach((el) => observer.observe(el));
  };

  // Product grid filter: buttons carry data-val, cards carry data-cat.
  const initProductFilter = () => {
    const grid = qs("#productGrid");
    if (!grid) return;

    const noResults = qs("#noResults");
    const buttons = qsa(".fbtn");
    const emptyMessages = {
      default: "Nothing here yet. New pieces are on their way.",
    };

    const applyFilter = (value) => {
      let visible = 0;

      qsa(".p-card", grid).forEach((card) => {
        const isVisible = value === "all" || card.dataset.cat === value;
        card.classList.toggle("hidden", !isVisible);
        if (isVisible) visible += 1;
      });

      buttons.forEach((button) => {
        const isActive = button.dataset.val === value;
        button.classList.toggle("active", isActive);
        button.setAttribute("aria-pressed", isActive ? "true" : "false");
      });

      if (noResults) {
        noResults.textContent = emptyMessages[value] || emptyMessages.default;
        noResults.classList.toggle("show", visible === 0);
      }
    };

    // Keep the address shareable: /collections/?category=men#products
    const rememberFilter = (value) => {
      const url = new URL(globalThis.location.href);
      if (value === "all") url.searchParams.delete("category");
      else url.searchParams.set("category", value);
      url.hash = "products";
      history.replaceState(null, "", url);
    };

    buttons.forEach((button) => {
      button.addEventListener("click", () => {
        applyFilter(button.dataset.val);
        rememberFilter(button.dataset.val);
      });
    });

    // Collection cards (Women / Men / Girls) open their part of the catalogue on this page.
    qsa("a[data-category]").forEach((link) => {
      link.addEventListener("click", (event) => {
        const value = link.dataset.category;
        if (!buttons.some((button) => button.dataset.val === value)) return;
        event.preventDefault();
        applyFilter(value);
        rememberFilter(value);
        const target = qs("#products");
        if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });

    const requestedFilter = new URLSearchParams(globalThis.location.search).get("category");
    const initialFilter = buttons.some((button) => button.dataset.val === requestedFilter)
      ? requestedFilter
      : "all";
    applyFilter(initialFilter);
  };

  // Until a real form endpoint is configured (data-route-email="true"),
  // show the thank-you panel without sending anything.
  const initContactForm = () => {
    const form = qs("#contactForm");
    const formWrapper = qs("#formWrapper");
    const okPanel = qs("#formOk");
    const resetBtn = qs("#resetForm");

    if (!form || !formWrapper || !okPanel) return;

    // Pre-select the topic when arriving from e.g. /contact/?topic=exhibition
    const topic = new URLSearchParams(globalThis.location.search).get("topic");
    const topicSelect = qs("#topic", form);
    if (topic && topicSelect && qs(`option[value="${CSS.escape(topic)}"]`, topicSelect)) {
      topicSelect.value = topic;
    }

    if (form.dataset.routeEmail === "true") return;

    form.addEventListener("submit", (event) => {
      event.preventDefault();
      formWrapper.hidden = true;
      okPanel.classList.add("vis");
      okPanel.focus();
    });

    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        form.reset();
        formWrapper.hidden = false;
        okPanel.classList.remove("vis");
      });
    }
  };

  const initToTop = () => {
    const button = qs("#toTop");
    if (!button) return;

    const onScroll = () => {
      button.classList.toggle("show", globalThis.scrollY > 400);
    };

    button.addEventListener("click", () => {
      globalThis.scrollTo({ top: 0, behavior: "smooth" });
    });

    onScroll();
    globalThis.addEventListener("scroll", onScroll, { passive: true });
  };

  const initDynamicYear = () => {
    const year = String(new Date().getFullYear());
    qsa("[data-year]").forEach((el) => {
      el.textContent = year;
    });
  };

  /* FAQ: open and close each answer with a smooth height animation.
     Without JS (or with reduced motion) <details> still works, just instantly. */
  const initFaq = () => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
    document.querySelectorAll(".faq-item").forEach((item) => {
      const summary = item.querySelector("summary");
      const body = item.querySelector(".faq-a");
      if (!summary || !body || !body.animate) return;
      let anim = null;

      summary.addEventListener("click", (event) => {
        if (reduce.matches) return;
        event.preventDefault();
        // A closed <details> can still report its answer's full height, so start from 0.
        const from = item.open ? body.getBoundingClientRect().height : 0;
        anim?.cancel();
        const opening = !item.open || item.classList.contains("closing");
        item.classList.toggle("closing", !opening);
        if (opening) {
          item.open = true;
          const to = body.scrollHeight;
          anim = body.animate(
            [{ height: `${from}px`, opacity: from ? 1 : 0 }, { height: `${to}px`, opacity: 1 }],
            { duration: 340, easing: "cubic-bezier(0.2, 0.7, 0.2, 1)" }
          );
        } else {
          anim = body.animate(
            [{ height: `${from}px`, opacity: 1 }, { height: "0px", opacity: 0 }],
            { duration: 260, easing: "cubic-bezier(0.4, 0, 0.6, 1)" }
          );
          anim.onfinish = () => {
            item.open = false;
            item.classList.remove("closing");
          };
        }
      });
    });
  };

  /* Gallery lightbox: links marked data-lightbox open in a <dialog> with
     previous/next (buttons, arrow keys, swipe). Without JS they open the image. */
  const initLightbox = () => {
    const dialog = document.querySelector(".lightbox");
    const links = [...document.querySelectorAll("a[data-lightbox]")];
    if (!dialog || !links.length || !dialog.showModal) return;
    const img = dialog.querySelector("img");
    const caption = dialog.querySelector("figcaption");
    let index = 0;

    const show = (i) => {
      index = (i + links.length) % links.length;
      const link = links[index];
      img.src = link.href;
      img.alt = link.querySelector("img")?.alt || "";
      caption.textContent = link.dataset.caption || "";
    };

    links.forEach((link, i) =>
      link.addEventListener("click", (event) => {
        event.preventDefault();
        show(i);
        dialog.showModal();
      })
    );
    dialog.querySelector(".lightbox-close").addEventListener("click", () => dialog.close());
    dialog.querySelector(".prev").addEventListener("click", () => show(index - 1));
    dialog.querySelector(".next").addEventListener("click", () => show(index + 1));
    dialog.addEventListener("click", (event) => {
      if (event.target === dialog) dialog.close(); // backdrop
    });
    dialog.addEventListener("keydown", (event) => {
      if (event.key === "ArrowLeft") show(index - 1);
      if (event.key === "ArrowRight") show(index + 1);
    });
    let startX = null;
    dialog.addEventListener("touchstart", (e) => (startX = e.touches[0].clientX), { passive: true });
    dialog.addEventListener("touchend", (e) => {
      if (startX === null) return;
      const dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 50) show(index + (dx < 0 ? 1 : -1));
      startX = null;
    });
  };

  document.documentElement.classList.remove("no-js");

  document.addEventListener("DOMContentLoaded", () => {
    initHeaderScroll();
    initNavActive();
    initMobileMenu();
    initReveal();
    initProductFilter();
    initContactForm();
    initToTop();
    initDynamicYear();
    initFaq();
    initLightbox();
  });
})();
