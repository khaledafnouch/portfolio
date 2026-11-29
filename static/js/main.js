const langToggleBtn = document.getElementById("lang-toggle");
const filterButtons = document.querySelectorAll(".filter-btn");
const productCards = document.querySelectorAll(".product-card");
const selectItemButtons = document.querySelectorAll(".select-item-btn");
const subjectInput = document.getElementById("selected-subject");

const navbar = document.getElementById("main-navbar");
const menuToggleBtn = document.getElementById("menu-toggle");
const navLinksContainer = document.getElementById("nav-links");
const navLinks = document.querySelectorAll(".nav-link");

const modal = document.getElementById("project-modal");
const modalCloseBtn = document.getElementById("modal-close");
const modalTitle = document.getElementById("modal-title");
const modalStack = document.getElementById("modal-stack");
const modalAbout = document.getElementById("modal-about");
const modalFeatures = document.getElementById("modal-features");
const modalBadge = document.getElementById("modal-badge");
const modalPrice = document.getElementById("modal-price");
const modalDemoLink = document.getElementById("modal-demo-link");
const modalDownloadLink = document.getElementById("modal-download-link");
const modalOrderBtn = document.getElementById("modal-order-btn");

// اللغة الافتراضية الفرنسية (fr) مع دعم العربية (ar)
let currentLang = localStorage.getItem("site_lang") || "fr";
let activeFilter = "all";

/**
 * @param {string} lang
 */
function updateFilterButtonsText(lang) {
  filterButtons.forEach((btn) => {
    const filterType = btn.getAttribute("data-filter");
    if (filterType === "all") {
      btn.textContent = lang === "fr" ? "Tous" : "الكل";
    } else {
      btn.textContent = btn.getAttribute(`data-${lang}`) || "";
    }
  });
}

/**
 * @param {string} lang
 */
function applyLanguage(lang) {
  document.documentElement.lang = lang;
  document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";

  document.querySelectorAll("[data-fr][data-ar]").forEach((el) => {
    if (!el.classList.contains("filter-btn")) {
      el.textContent = el.getAttribute(`data-${lang}`) || "";
    }
  });

  document.querySelectorAll("[data-placeholder-fr][data-placeholder-ar]").forEach((el) => {
    /** @type {HTMLInputElement | HTMLTextAreaElement} */
    const inputEl = /** @type {any} */ (el);
    inputEl.placeholder = el.getAttribute(`data-placeholder-${lang}`) || "";
  });

  updateFilterButtonsText(lang);

  if (langToggleBtn) {
    langToggleBtn.textContent = lang === "fr" ? "العربية" : "Français";
  }
  localStorage.setItem("site_lang", lang);
}

/**
 * @param {string} filterType
 */
function filterProducts(filterType) {
  activeFilter = filterType;

  filterButtons.forEach((btn) => {
    btn.classList.toggle("active", btn.getAttribute("data-filter") === filterType);
  });

  productCards.forEach((card) => {
    const cardType = card.getAttribute("data-type");
    const shouldShow = filterType === "all" || cardType === filterType;
    card.classList.toggle("hidden", !shouldShow);
  });
}

/** @param {HTMLElement} card */
function openProjectModal(card) {
  if (!modal) return;

  const title = card.getAttribute(`data-title-${currentLang}`) || "";
  const about = card.getAttribute(`data-about-${currentLang}`) || "";
  const featuresRaw = card.getAttribute(`data-features-${currentLang}`) || "";
  const stack = card.getAttribute("data-stack") || "";
  const pricing = card.getAttribute("data-pricing") || "free";
  const price = card.getAttribute("data-price") || "0";
  const demoUrl = card.getAttribute("data-demo") || "";
  const downloadUrl = card.getAttribute("data-download") || "";

  if (modalTitle) modalTitle.textContent = title;
  if (modalStack) modalStack.textContent = stack;
  if (modalAbout) modalAbout.textContent = about;

  if (modalBadge) {
    modalBadge.className = `badge ${pricing === "paid" ? "badge-paid" : "badge-free"}`;
    if (pricing === "paid") {
      modalBadge.textContent = currentLang === "fr" ? "Payant" : "مدفوع";
    } else {
      modalBadge.textContent = currentLang === "fr" ? "Gratuit" : "مجاني";
    }
  }

  if (modalPrice) {
    if (pricing === "paid") {
      modalPrice.textContent = `${price} TND`;
    } else {
      modalPrice.textContent = currentLang === "fr" ? "0 TND" : "مجاني";
    }
  }

  if (modalFeatures) {
    modalFeatures.innerHTML = "";
    featuresRaw
      .split("\n")
      .map((line) => line.trim())
      .filter(Boolean)
      .forEach((feat) => {
        const li = document.createElement("li");
        li.textContent = feat;
        modalFeatures.appendChild(li);
      });
  }

  if (modalDemoLink) {
    if (demoUrl) {
      modalDemoLink.href = demoUrl;
      modalDemoLink.textContent = currentLang === "fr" ? "Essayer (Démo)" : "تجربة مباشرة";
      modalDemoLink.classList.remove("hidden");
    } else {
      modalDemoLink.href = "#";
      modalDemoLink.classList.add("hidden");
    }
  }

  if (modalDownloadLink) {
    if (pricing === "free" && downloadUrl) {
      modalDownloadLink.href = downloadUrl;
      modalDownloadLink.textContent = currentLang === "fr" ? "Télécharger" : "تحميل";
      modalDownloadLink.classList.remove("hidden");
    } else {
      modalDownloadLink.href = "#";
      modalDownloadLink.classList.add("hidden");
    }
  }

  if (modalOrderBtn) {
    if (pricing === "paid") {
      modalOrderBtn.textContent = currentLang === "fr" ? "Commander / Acheter" : "طلب / شراء";
      modalOrderBtn.classList.remove("hidden");
      modalOrderBtn.onclick = () => {
        closeProjectModal();
        if (subjectInput) {
          subjectInput.value = `${title} (${price} TND)`;
        }
        const contactSection = document.getElementById("contact");
        if (contactSection) {
          contactSection.scrollIntoView({ behavior: "smooth" });
        }
      };
    } else {
      modalOrderBtn.classList.add("hidden");
    }
  }

  modal.classList.add("open");
  modal.setAttribute("aria-hidden", "false");
}

function closeProjectModal() {
  if (!modal) return;
  modal.classList.remove("open");
  modal.setAttribute("aria-hidden", "true");
}

if (langToggleBtn) {
  langToggleBtn.addEventListener("click", () => {
    currentLang = currentLang === "fr" ? "ar" : "fr";
    applyLanguage(currentLang);
  });
}

filterButtons.forEach((btn) => {
  btn.addEventListener("click", () => {
    filterProducts(btn.getAttribute("data-filter") || "all");
  });
});

selectItemButtons.forEach((btn) => {
  btn.addEventListener("click", () => {
    const itemLabel = btn.getAttribute(`data-item-${currentLang}`);
    if (subjectInput && itemLabel) {
      subjectInput.value = itemLabel;
    }
    const contactSection = document.getElementById("contact");
    if (contactSection) {
      contactSection.scrollIntoView({ behavior: "smooth" });
    }
  });
});

productCards.forEach((card) => {
  card.addEventListener("click", (e) => {
    const target = /** @type {HTMLElement | null} */ (e.target);
    if (target && target.closest("a, button.btn-primary")) return;
    openProjectModal(card);
  });
});

if (modalCloseBtn) {
  modalCloseBtn.addEventListener("click", closeProjectModal);
}

if (modal) {
  modal.addEventListener("click", (e) => {
    if (e.target === modal) closeProjectModal();
  });
}

// قائمة الهاتف للهيدر
if (menuToggleBtn && navLinksContainer) {
  menuToggleBtn.addEventListener("click", () => {
    const isOpen = navLinksContainer.classList.toggle("open");
    menuToggleBtn.setAttribute("aria-expanded", String(isOpen));
  });

  navLinks.forEach((link) => {
    link.addEventListener("click", () => {
      navLinksContainer.classList.remove("open");
      menuToggleBtn.setAttribute("aria-expanded", "false");
    });
  });
}

// ظل الهيدر عند التمرير
window.addEventListener("scroll", () => {
  if (!navbar) return;
  navbar.classList.toggle("scrolled", window.scrollY > 12);
});

// التهيئة عند تحميل الصفحة
applyLanguage(currentLang);
filterProducts(activeFilter);
