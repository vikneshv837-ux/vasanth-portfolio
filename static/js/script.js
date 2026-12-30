// ============================================================
//   Vasanth Portfolio — Main JavaScript
// ============================================================

document.addEventListener('DOMContentLoaded', () => {

    // ── Night / Morning Theme Switch ──────────────────────
    const themeToggle = document.getElementById('themeToggle');
    const isLightMode = () => document.documentElement.getAttribute('data-theme') === 'light';

    function applyTheme(mode) {
        if (mode === 'light') {
            document.documentElement.setAttribute('data-theme', 'light');
            if (themeToggle) {
                themeToggle.setAttribute('aria-checked', 'true');
                themeToggle.setAttribute('title', 'Switch to Night mode');
            }
        } else {
            document.documentElement.removeAttribute('data-theme');
            if (themeToggle) {
                themeToggle.setAttribute('aria-checked', 'false');
                themeToggle.setAttribute('title', 'Switch to Morning mode');
            }
        }
        try { localStorage.setItem('portfolio-theme', mode); } catch (e) {}
    }

    // Sync initial ARIA state
    applyTheme(isLightMode() ? 'light' : 'dark');

    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            applyTheme(isLightMode() ? 'dark' : 'light');
        });
    }

    // ── Custom Cursor ─────────────────────────────────────
    const cursor = document.getElementById('cursor');
    const cursorFollower = document.getElementById('cursorFollower');
    let mouseX = 0, mouseY = 0;
    let followerX = 0, followerY = 0;

    if (cursor && cursorFollower) {
        document.addEventListener('mousemove', e => {
            mouseX = e.clientX;
            mouseY = e.clientY;
            cursor.style.left = mouseX + 'px';
            cursor.style.top  = mouseY + 'px';
        });

        // Smooth follower animation
        function animateFollower() {
            followerX += (mouseX - followerX) * 0.12;
            
            followerY += (mouseY - followerY) * 0.12;
            cursorFollower.style.left = followerX + 'px';
            cursorFollower.style.top  = followerY + 'px';
            requestAnimationFrame(animateFollower);
        }
        animateFollower();

        // Grow cursor on interactive elements
        document.querySelectorAll('a, button, .tab-btn, .skill-card, .project-card').forEach(el => {
            el.addEventListener('mouseenter', () => {
                cursor.style.transform = 'translate(-50%, -50%) scale(2)';
                cursorFollower.style.transform = 'translate(-50%, -50%) scale(0.5)';
            });
            el.addEventListener('mouseleave', () => {
                cursor.style.transform = 'translate(-50%, -50%) scale(1)';
                cursorFollower.style.transform = 'translate(-50%, -50%) scale(1)';
            });
        });
    }

    // ── Particle Canvas ───────────────────────────────────
    const canvas = document.getElementById('particleCanvas');
    if (canvas) {
        const ctx = canvas.getContext('2d');
        let particles = [];
        const PARTICLE_COUNT = 60;

        function resize() {
            canvas.width  = window.innerWidth;
            canvas.height = window.innerHeight;
        }
        resize();
        window.addEventListener('resize', resize);

        class Particle {
            constructor() { this.reset(); }
            reset() {
                this.x     = Math.random() * canvas.width;
                this.y     = Math.random() * canvas.height;
                this.vx    = (Math.random() - 0.5) * 0.45;
                this.vy    = (Math.random() - 0.5) * 0.45;
                this.size  = Math.random() * 2.2 + 0.8;
                this.alpha = Math.random() * 0.65 + 0.2;
                this.color = Math.random() > 0.5 ? '#00d4ff' : (Math.random() > 0.5 ? '#a855f7' : '#22c55e');
            }
            update() {
                this.x += this.vx;
                this.y += this.vy;
                // Gentle mouse drift interaction across all pages
                const dx = mouseX - this.x;
                const dy = mouseY - this.y;
                const dist = Math.sqrt(dx * dx + dy * dy);
                if (dist < 140 && dist > 1) {
                    this.x -= (dx / dist) * 0.35;
                    this.y -= (dy / dist) * 0.35;
                }
                if (this.x < 0 || this.x > canvas.width ||
                    this.y < 0 || this.y > canvas.height) this.reset();
            }
            draw() {
                ctx.beginPath();
                ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
                ctx.fillStyle = isLightMode()
                    ? (this.color === '#00d4ff' ? '#0284c7' : (this.color === '#a855f7' ? '#7c3aed' : '#16a34a'))
                    : this.color;
                ctx.globalAlpha = isLightMode() ? this.alpha * 0.55 : this.alpha;
                ctx.fill();
                ctx.globalAlpha = 1;
            }
        }

        for (let i = 0; i < PARTICLE_COUNT; i++) particles.push(new Particle());

        // Draw connections between nearby particles
        function drawConnections() {
            const lineColor = isLightMode() ? '#0284c7' : '#00d4ff';
            const lineOpacity = isLightMode() ? 0.1 : 0.15;
            for (let i = 0; i < particles.length; i++) {
                for (let j = i + 1; j < particles.length; j++) {
                    const dx = particles[i].x - particles[j].x;
                    const dy = particles[i].y - particles[j].y;
                    const dist = Math.sqrt(dx * dx + dy * dy);
                    if (dist < 120) {
                        ctx.beginPath();
                        ctx.moveTo(particles[i].x, particles[i].y);
                        ctx.lineTo(particles[j].x, particles[j].y);
                        ctx.strokeStyle = lineColor;
                        ctx.globalAlpha = (1 - dist / 120) * lineOpacity;
                        ctx.lineWidth = 0.5;
                        ctx.stroke();
                        ctx.globalAlpha = 1;
                    }
                }
            }
        }

        function animate() {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            particles.forEach(p => { p.update(); p.draw(); });
            drawConnections();
            requestAnimationFrame(animate);
        }
        animate();
    }

    // ── Navbar Scroll ─────────────────────────────────────
    const navbar = document.getElementById('navbar');
    if (navbar) {
        window.addEventListener('scroll', () => {
            navbar.classList.toggle('scrolled', window.scrollY > 40);
        });
    }

    // ── Mobile Hamburger ──────────────────────────────────
    const hamburger = document.getElementById('hamburger');
    const navLinks  = document.getElementById('navLinks');
    if (hamburger && navLinks) {
        hamburger.addEventListener('click', () => {
            navLinks.classList.toggle('open');
        });
        document.querySelectorAll('.nav-link').forEach(link => {
            link.addEventListener('click', () => navLinks.classList.remove('open'));
        });
        document.addEventListener('click', e => {
            if (!navbar.contains(e.target)) navLinks.classList.remove('open');
        });
    }

    // ── Flash Auto-Dismiss ────────────────────────────────
    const flashMsg = document.getElementById('flashMsg');
    if (flashMsg) {
        setTimeout(() => {
            flashMsg.style.opacity = '0';
            flashMsg.style.transform = 'translateX(30px)';
            flashMsg.style.transition = 'all 0.5s ease';
            setTimeout(() => flashMsg.remove(), 500);
        }, 5000);
    }

    // ── Scroll Reveal (generic fallback) ──────────────────
    const revealObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
                revealObserver.unobserve(entry.target);
            }
        });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

    document.querySelectorAll('.reveal').forEach((el, i) => {
        el.style.transitionDelay = `${i * 60}ms`;
        revealObserver.observe(el);
    });

    // ── Form Validation Highlighting ─────────────────────
    document.querySelectorAll('form input[required], form textarea[required]').forEach(input => {
        input.addEventListener('blur', () => {
            input.style.borderColor = input.value.trim()
                ? 'rgba(34, 197, 94, 0.5)'
                : 'rgba(239, 68, 68, 0.5)';
        });
        input.addEventListener('input', () => {
            if (input.value.trim()) input.style.borderColor = 'rgba(34, 197, 94, 0.5)';
        });
    });

    // ── Smooth active nav highlight on scroll ─────────────
    const sections = document.querySelectorAll('section[id]');
    if (sections.length > 0) {
        const scrollSpy = new IntersectionObserver(entries => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
                    const active = document.querySelector(`.nav-link[href="#${entry.target.id}"]`);
                    if (active) active.classList.add('active');
                }
            });
        }, { threshold: 0.5 });
        sections.forEach(s => scrollSpy.observe(s));
    }

    console.log('%c✦ Vasanth Portfolio loaded ✦', 'color: #00d4ff; font-family: monospace; font-size: 14px;');
});
