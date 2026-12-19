document.addEventListener('DOMContentLoaded', () => {
  // Matrix rain effect
  const matrixCanvas = document.getElementById('matrix');
  if (matrixCanvas) {
    const matrixCtx = matrixCanvas.getContext('2d');
    const chars = 'アイウエオカキクケコサシスセソタチツテトナニヌネノハヒフヘホマミムメモヤユヨラリルレロワンウェ';
    const fontSize = 14;
    const columns = [];

    matrixCanvas.width = window.innerWidth;
    matrixCanvas.height = window.innerHeight;

    const fontColor = 'rgba(0, 255, 239, 0.6)';

    for (let x = 0; x < matrixCanvas.width / fontSize; x++) {
      columns[x] = Math.random() * matrixCanvas.height;
    }

    function drawMatrix() {
      // Fundo sutil: limpar com transparência bem leve
      matrixCtx.fillStyle = 'rgba(10, 10, 15, 0.015)';
      matrixCtx.fillRect(0, 0, matrixCanvas.width, matrixCanvas.height);

      matrixCtx.fillStyle = fontColor;
      matrixCtx.font = (fontSize - 2) + 'px monospace';

      // Menos colunas — efeito mais leve
      const activeColumns = Math.max(1, Math.floor(columns.length * 0.3));

      for (let i = 0; i < columns.length; i++) {
        // Apenas algumas colunas têm texto a cada frame
        const shouldDraw = i < activeColumns || Math.random() > 0.8;
        if (!shouldDraw) continue;

        const text = chars.charAt(Math.floor(Math.random() * chars.length));
        matrixCtx.fillText(text, i * fontSize, columns[i] * fontSize);

        // Scroll mais lento e raro
        if (columns[i] * fontSize > matrixCanvas.height && Math.random() > 0.98) {
          columns[i] = 0;
        }
        columns[i] += 0.3; // incremental menor
      }
    }

    setInterval(drawMatrix, 150);
  }

  // Terminal line animation
  const lines = document.querySelectorAll('.terminal .line');
  if (lines.length > 0) {
    lines.forEach((line, index) => {
      line.style.opacity = '0';
      line.style.transform = 'translateY(20px)';

      setTimeout(() => {
        line.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        line.style.opacity = '1';
        line.style.transform = 'translateY(0)';
      }, index * 150);
    });
  }

  // Glow on hover for social links
  const socialLinks = document.querySelectorAll('.social-links .btn');
  socialLinks.forEach(link => {
    link.addEventListener('mouseenter', () => {
      link.style.boxShadow = '0 0 30px rgba(0, 255, 239, 0.5)';
    });
    link.addEventListener('mouseleave', () => {
      link.style.boxShadow = 'none';
    });
  });

  // Card hover effects
  const cards = document.querySelectorAll('.card');
  cards.forEach(card => {
    card.addEventListener('mouseenter', () => {
      card.style.transform = 'translateY(-4px)';
      card.style.boxShadow = '0 8px 30px rgba(0, 255, 239, 0.2)';
    });
    card.addEventListener('mouseleave', () => {
      card.style.transform = 'translateY(0)';
      card.style.boxShadow = 'none';
    });
  });

  // Smooth scroll for anchor links
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  // Scroll reveal on load
  const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
  };

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
      }
    });
  }, observerOptions);

  // Initialize scroll reveal for sections
  document.querySelectorAll('.section:not(.hero)').forEach(section => {
    section.style.opacity = '0';
    section.style.transform = 'translateY(40px)';
    section.style.transition = 'opacity 0.8s ease, transform 0.8s ease';
    observer.observe(section);
  });

  // Avatar eye interaction
  const avatar = document.querySelector('.avatar');
  if (avatar) {
    let mouseX = 0;
    let mouseY = 0;

    document.addEventListener('mousemove', (e) => {
      mouseX = (e.clientX / window.innerWidth - 0.5) * 20;
      mouseY = (e.clientY / window.innerHeight - 0.5) * 20;
    });

    setInterval(() => {
      const eyes = document.querySelectorAll('.eye');
      eyes.forEach((eye, i) => {
        const offset = i === 0 ? -20 : 20;
        eye.style.transform = `translateX(${mouseX + offset}px) translateY(${mouseY}px)`;
      });
    }, 50);
  }

  // Toast notification system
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

  // Initialize showToast if exists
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