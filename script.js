const copyButtons = document.querySelectorAll("[data-copy-prompt]");
const toast = document.querySelector("#toast");
let toastTimeout;

function showToast(message) {
  window.clearTimeout(toastTimeout);
  toast.textContent = message;
  toast.classList.add("show");
  toastTimeout = window.setTimeout(() => {
    toast.classList.remove("show");
  }, 2800);
}

for (const button of copyButtons) {
  button.addEventListener("click", async () => {
    const promptPath = button.dataset.copyPrompt;

    try {
      const response = await fetch(promptPath);
      if (!response.ok) {
        throw new Error(`Não foi possível carregar ${promptPath} (${response.status}).`);
      }

      const prompt = await response.text();
      if (!navigator.clipboard) {
        throw new Error("A área de transferência não está disponível neste contexto.");
      }

      await navigator.clipboard.writeText(prompt);
      showToast("Prompt copiado. Pronto para colar.");
    } catch (error) {
      console.error("Falha ao copiar o prompt:", error);
      showToast("Não foi possível copiar. Use o botão de download.");
    }
  });
}
