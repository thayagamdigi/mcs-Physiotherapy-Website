// PLACEHOLDER: put the verified WhatsApp number here, digits only with country code (91XXXXXXXXXX)
const WHATSAPP_NUMBER = "REPLACE_WITH_VERIFIED_NUMBER";
const ready = /^\d{11,15}$/.test(WHATSAPP_NUMBER);
document.querySelectorAll("[data-wa]").forEach(a => {
  if (ready) a.href = `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent("Hello, I would like an appointment.")}`;
  else a.textContent = "[WhatsApp number pending]";
});
const menu = document.querySelector(".menu");
menu.onclick = () => menu.setAttribute("aria-expanded", document.querySelector("nav").classList.toggle("open"));
const open = document.getElementById("open");
if (open) {
  const t = new Date(Date.now() + 19800000), h = t.getUTCHours(), end = t.getUTCDay() ? 21 : 14;
  open.textContent = h >= 9 && h < end ? `Open now until ${end - 12} pm` : "Closed now, opens at 9 am";
}
if (window.lucide) lucide.createIcons();
