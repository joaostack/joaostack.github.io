document.addEventListener('DOMContentLoaded', () => {

  // Copy to clipboard
  document.querySelectorAll('.btn.copy').forEach(btn => {
    btn.addEventListener('click', () => {
      const code = btn.dataset.code;
      navigator.clipboard.writeText(code).then(() => {
        showToast('Copiado!');
      });
    });
  });

  // Toast system
  const toastEl = document.querySelector('#toast');
  if (toastEl) {
    window.showToast = function(message) {
      toastEl.textContent = message;
      toastEl.classList.add('show');
      setTimeout(() => {
        toastEl.classList.remove('show');
      }, 3000);
    };
  }
  if (typeof showToast === 'undefined') {
    window.showToast = (message) => {
      const toast = document.querySelector('.toast');
      if (toast) {
        toast.textContent = message;
        toast.classList.add('show');
        setTimeout(() => toast.classList.remove('show'), 3000);
      }
    };
  }
});

// OS toggle
document.getElementById('os-select').addEventListener('change', e => {
  const linux = document.getElementById('openclaw-linux');
  const windows = document.getElementById('openclaw-windows');
  if (e.target.value === 'linux') {
    linux.style.display = 'block';
    windows.style.display = 'none';
  } else {
    linux.style.display = 'none';
    windows.style.display = 'block';
  }
});

// Proxy type toggle
document.getElementById('proxy-type').addEventListener('change', e => {
  const socks = document.querySelector('#card-9router .cmd-block:last-child');
  const http = document.querySelector('#card-9router .cmd-block:first-child');
  if (e.target.value === 'socks5') {
    socks.style.display = 'block';
    http.style.display = 'none';
  } else {
    socks.style.display = 'none';
    http.style.display = 'block';
  }
});

function copyCmd(id) {
  const block = document.getElementById(id);
  const text = block.querySelector('code').innerText;
  navigator.clipboard.writeText(text).then(() => {
    showToast('Copiado!');
  });
}
