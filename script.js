document.getElementById("year").textContent = new Date().getFullYear();
const menu = document.getElementById("menu"), nav = document.getElementById("nav");
const set = (o) => { nav.classList.toggle("open", o); menu.setAttribute("aria-expanded", o); };
menu.addEventListener("click", () => set(!nav.classList.contains("open")));
nav.addEventListener("click", () => set(false));

// Ouvre la messagerie du visiteur avec le message prérempli
const form = document.getElementById("form");
form.addEventListener("submit", (ev) => {
  ev.preventDefault();
  const d = new FormData(form);
  location.href = `mailto:${form.dataset.mail}?subject=${encodeURIComponent("Portfolio — " + d.get("nom"))}&body=${encodeURIComponent(d.get("message"))}`;
});

// Thème clair / sombre
document.getElementById("theme").addEventListener("click", () => {
  const r = document.documentElement, th = r.dataset.theme === "dark" ? "light" : "dark";
  r.dataset.theme = th;
  try { localStorage.setItem("mode", th); } catch (e) {}
});

const still = matchMedia("(prefers-reduced-motion: reduce)").matches;

// Apparition des blocs et du grand titre de contact
const io = new IntersectionObserver((es) => es.forEach((x) => {
  if (!x.isIntersecting) return;
  x.target.classList.add("in");
  io.unobserve(x.target);
}), { threshold: 0.15 });
document.querySelectorAll(".reveal, .giant").forEach((el) => io.observe(el));
document.querySelectorAll(".giant .w").forEach((w, k) => (w.style.transitionDelay = k * 70 + "ms"));

// « À propos » : les mots s'allument au fil du défilement
const words = [...document.querySelectorAll(".about .w")];
const big = document.querySelector(".about .big");
const light = () => {
  const r = big.getBoundingClientRect(), vh = innerHeight;
  const p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
  const n = Math.round(p * words.length);
  words.forEach((w, k) => w.classList.toggle("on", k < n));
};
if (still) words.forEach((w) => w.classList.add("on"));
else { addEventListener("scroll", light, { passive: true }); light(); }

// Compteurs
if (!still) {
  const co = new IntersectionObserver((es) => es.forEach((x) => {
    if (!x.isIntersecting) return;
    co.unobserve(x.target);
    const end = +x.target.dataset.n;
    let n = 0;
    x.target.textContent = 0;
    const id = setInterval(() => { x.target.textContent = ++n; if (n >= end) clearInterval(id); }, 160);
  }), { threshold: 0.6 });
  document.querySelectorAll(".stats dd").forEach((d) => co.observe(d));
}
