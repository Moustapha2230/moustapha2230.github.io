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
// Thème sombre / clair
document.getElementById("theme").addEventListener("click", () => {
  const r = document.documentElement, th = r.dataset.theme === "dark" ? "light" : "dark";
  r.dataset.theme = th;
  try { localStorage.setItem("mode", th); } catch (e) {}
});
// Compteurs animés des cercles
if (!matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const io = new IntersectionObserver((es) => es.forEach((x) => {
    if (!x.isIntersecting) return;
    io.unobserve(x.target);
    const end = +x.target.textContent;
    let n = 0;
    x.target.textContent = 0;
    const id = setInterval(() => { x.target.textContent = ++n; if (n >= end) clearInterval(id); }, 220);
  }));
  document.querySelectorAll(".stats dd").forEach((d) => io.observe(d));
}
