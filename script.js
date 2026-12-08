const copyButton = document.querySelector('#copyButton');
const toast = document.querySelector('#toast');

copyButton?.addEventListener('click', async () => {
  const value = copyButton.dataset.copy;
  try {
    await navigator.clipboard.writeText(value);
    toast.classList.add('show');
    copyButton.innerHTML = '<span>✓</span> comando copiado';
    setTimeout(() => {
      toast.classList.remove('show');
      copyButton.innerHTML = '<span>⧉</span> copiar comando';
    }, 2200);
  } catch {
    window.prompt('Copie o comando:', value);
  }
});
