document.addEventListener('DOMContentLoaded', () => {
  // Terminal initialization - add boot line
  const terminal = document.querySelector('.terminal');
  if (terminal) {
    const bootLine = document.createElement('div');
    bootLine.className = 'line';
    bootLine.innerHTML = '<span class="ok">[OK]</span> sistema inicializado · JARVIS online';
    terminal.insertBefore(bootLine, terminal.firstChild);
  }

  // Terminal line animation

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