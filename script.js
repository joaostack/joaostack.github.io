/* Progressive enhancement: all navigation and code remain usable without JS. */
"use strict";

async function copyText(text) {
  if (navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
    try {
      await navigator.clipboard.writeText(text);
      return true;
    } catch (_) {
      // Fall back when clipboard permission is unavailable.
    }
  }
  const field = document.createElement("textarea");
  const active = document.activeElement;
  field.value = text;
  field.setAttribute("readonly", "");
  field.style.position = "fixed";
  field.style.opacity = "0";
  document.body.appendChild(field);
  field.select();
  let copied = false;
  try { copied = document.execCommand("copy"); } catch (_) { copied = false; }
  field.remove();
  if (active && typeof active.focus === "function") active.focus();
  return copied;
}

function bindCopyButtons() {
  const status = document.getElementById("copy-status");
  document.querySelectorAll("[data-copy]").forEach((button) => {
    const source = document.getElementById(button.dataset.copy);
    if (!source) return;
    button.hidden = false;
    button.addEventListener("click", async () => {
      const copied = await copyText(source.textContent);
      button.textContent = copied ? "Copiado!" : "Copie o texto";
      if (status) status.textContent = copied ? "Comando copiado." : "Selecione e copie o texto manualmente.";
      window.setTimeout(() => { button.textContent = "Copiar"; }, 1800);
    });
  });
}
bindCopyButtons();
