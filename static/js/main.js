/**
 * SAFQA - Main JavaScript
 * Premium Group Buying Platform
 */

// ============================================================
// INITIALIZATION
// ============================================================

document.addEventListener('DOMContentLoaded', function() {
    initLanguage();
    initIntroSplash();
    initAnimations();
    initInlineStylesFromData();
    initMotionSensor();
    initCountdowns();
    initStatCounters();
    initMobileMenu();
    initFilterSystem();
});

// Apply animation delays and progress widths from data- attributes (avoids inline-style templating issues)
function initInlineStylesFromData() {
    document.querySelectorAll('[data-anim-delay]').forEach(el => {
        const v = parseFloat(el.dataset.animDelay);
        if (!Number.isNaN(v)) el.style.animationDelay = `${v}s`;
    });
    document.querySelectorAll('.progress-fill[data-progress]').forEach(el => {
        const p = parseFloat(el.dataset.progress);
        if (!Number.isNaN(p)) el.style.width = `${p}%`;
    });
}

// ============================================================
// MOTION SENSOR (mouse parallax + card tilt)
// ============================================================

function initMotionSensor() {
    // Respect reduced motion
    const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduceMotion) return;

    const root = document.documentElement;
    let mx = 0.5;
    let my = 0.5;
    let raf = 0;

    function tick() {
        raf = 0;
        root.style.setProperty('--mx', String(mx));
        root.style.setProperty('--my', String(my));
    }

    const hasFinePointer = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    const isTouch = 'ontouchstart' in window || navigator.maxTouchPoints > 0;

    // Desktop / laptop: mouse parallax
    if (hasFinePointer) {
        window.addEventListener('mousemove', (e) => {
            mx = e.clientX / Math.max(1, window.innerWidth);
            my = e.clientY / Math.max(1, window.innerHeight);
            if (!raf) raf = requestAnimationFrame(tick);
        }, { passive: true });

        // Card tilt on hover
        document.querySelectorAll('.deal-card, .bento-card, .product-card, .category-card').forEach((card) => {
            card.addEventListener('mousemove', (e) => {
                const r = card.getBoundingClientRect();
                const x = (e.clientX - r.left) / Math.max(1, r.width) - 0.5;
                const y = (e.clientY - r.top) / Math.max(1, r.height) - 0.5;
                card.style.setProperty('--tx', String(x));
                card.style.setProperty('--ty', String(y));
                card.classList.add('tilting');
            }, { passive: true });

            card.addEventListener('mouseleave', () => {
                card.classList.remove('tilting');
                card.style.removeProperty('--tx');
                card.style.removeProperty('--ty');
            }, { passive: true });
        });
        return;
    }

    // Phones / tablets: touch parallax (no hover, no permission prompts)
    if (isTouch) {
        window.addEventListener('touchmove', (e) => {
            const t = e.touches && e.touches[0];
            if (!t) return;
            mx = t.clientX / Math.max(1, window.innerWidth);
            my = t.clientY / Math.max(1, window.innerHeight);
            if (!raf) raf = requestAnimationFrame(tick);
        }, { passive: true });
    }

    // Optional: gyro parallax where allowed (Android usually works; iOS requires permission so we skip prompting)
    if ('DeviceOrientationEvent' in window) {
        window.addEventListener('deviceorientation', (e) => {
            // gamma: left/right (-90..90), beta: front/back (-180..180)
            const g = typeof e.gamma === 'number' ? e.gamma : 0;
            const b = typeof e.beta === 'number' ? e.beta : 0;
            // map to 0..1 with small range
            mx = Math.min(1, Math.max(0, 0.5 + (g / 90) * 0.18));
            my = Math.min(1, Math.max(0, 0.5 + (b / 180) * 0.12));
            if (!raf) raf = requestAnimationFrame(tick);
        }, { passive: true });
    }
}

// ============================================================
// LANGUAGE SYSTEM
// ============================================================

function initLanguage() {
    const savedLang = localStorage.getItem('safqa_lang') || 'ar';
    setLanguage(savedLang);
}

function toggleLanguage() {
    const html = document.documentElement;
    const currentLang = html.dataset.lang || 'ar';
    const newLang = currentLang === 'ar' ? 'en' : 'ar';
    setLanguage(newLang);
    localStorage.setItem('safqa_lang', newLang);
}

function setLanguage(lang) {
    const html = document.documentElement;
    html.setAttribute('lang', lang);
    html.setAttribute('dir', lang === 'ar' ? 'rtl' : 'ltr');
    html.dataset.lang = lang;
    
    // Update all translatable elements
    document.querySelectorAll('[data-ar][data-en]').forEach(el => {
        el.textContent = el.dataset[lang];
    });
    
    // Update placeholders
    document.querySelectorAll('[data-placeholder-ar][data-placeholder-en]').forEach(el => {
        el.placeholder = el.dataset[`placeholder${lang === 'ar' ? 'Ar' : 'En'}`];
    });
    
    // Update lang toggle active state
    document.querySelectorAll('.lang-option').forEach(opt => {
        opt.classList.toggle('active', opt.dataset.lang === lang);
    });
}

// ============================================================
// INTRO SPLASH
// ============================================================

function initIntroSplash() {
    const splash = document.getElementById('introSplash');
    if (!splash) return;

    // Allow forcing the intro for testing: /?intro=1
    const params = new URLSearchParams(window.location.search);
    const forceIntro = params.get('intro') === '1';
    
    // Check if already shown this session
    if (!forceIntro && sessionStorage.getItem('intro_shown')) {
        splash.classList.add('hidden');
        return;
    }
    
    const video = document.getElementById('introVideo');
    const textElement = document.getElementById('introText');
    const playBtn = document.getElementById('introPlayBtn');
    const videoContainer = splash.querySelector('.intro-video-container');
    
    // Intro overlay text intentionally removed (per request)
    
    // Ensure video end triggers transition (more reliable than only timeout)
    if (video) {
        video.addEventListener('ended', skipIntro, { once: true });
    }

    function showFallback() {
        if (videoContainer) videoContainer.classList.add('show-fallback');
        if (playBtn) playBtn.classList.add('show');
    }

    function tryPlay() {
        if (!video) return;
        const p = video.play();
        if (p && typeof p.catch === 'function') {
            p.catch(() => {
                // Autoplay blocked or codec issue → show fallback play button
                showFallback();
            });
        }
    }

    if (video) {
        // If video errors (codec unsupported), show fallback UI
        video.addEventListener('error', showFallback, { once: true });
    }

    // Start video and text animation
    tryPlay();

    if (playBtn && video) {
        playBtn.addEventListener('click', () => {
            // User gesture → Chrome will always allow play here
            playBtn.classList.remove('show');
            if (videoContainer) videoContainer.classList.remove('show-fallback');
            tryPlay();
        });
    }
    
    if (textElement) {
        textElement.textContent = '';
        textElement.classList.remove('typing');
        textElement.style.display = 'none';
    }
    
    // Auto-hide after 8 seconds (fallback if video doesn't fire ended)
    setTimeout(() => skipIntro(), 8000);
}

function skipIntro() {
    const splash = document.getElementById('introSplash');
    if (splash) {
        splash.classList.add('hidden');
        sessionStorage.setItem('intro_shown', 'true');
        
        // Trigger page enter animation
        document.querySelector('.main-content')?.classList.add('page-transition-enter');
    }
}

// ============================================================
// SCROLL ANIMATIONS
// ============================================================

function initAnimations() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('visible');
            }
        });
    }, {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    });
    
    document.querySelectorAll('.animate-on-scroll').forEach(el => {
        observer.observe(el);
    });
}

// ============================================================
// COUNTDOWN TIMERS
// ============================================================

function initCountdowns() {
    document.querySelectorAll('[data-deadline]').forEach(countdownEl => {
        updateCountdown(countdownEl);
        setInterval(() => updateCountdown(countdownEl), 1000);
    });
}

function updateCountdown(element) {
    const deadline = new Date(element.dataset.deadline);
    const now = new Date();
    const diff = deadline - now;
    
    if (diff <= 0) {
        const timerEl = element.querySelector('.countdown-timer');
        if (timerEl) {
            timerEl.textContent = element.closest('[data-lang="en"]') ? 'Expired' : 'انتهى';
        }
        return;
    }
    
    const days = Math.floor(diff / (1000 * 60 * 60 * 24));
    const hours = Math.floor((diff % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
    const minutes = Math.floor((diff % (1000 * 60 * 60)) / (1000 * 60));
    const seconds = Math.floor((diff % (1000 * 60)) / 1000);
    
    // Update compact timer
    const timerEl = element.querySelector('.countdown-timer');
    if (timerEl) {
        if (days > 0) {
            timerEl.textContent = `${days}d ${hours}h ${minutes}m`;
        } else {
            timerEl.textContent = `${String(hours).padStart(2, '0')}:${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
        }
    }
    
    // Update box countdown
    const daysEl = element.querySelector('.countdown-value.days');
    const hoursEl = element.querySelector('.countdown-value.hours');
    const minutesEl = element.querySelector('.countdown-value.minutes');
    const secondsEl = element.querySelector('.countdown-value.seconds');
    
    if (daysEl) daysEl.textContent = String(days).padStart(2, '0');
    if (hoursEl) hoursEl.textContent = String(hours).padStart(2, '0');
    if (minutesEl) minutesEl.textContent = String(minutes).padStart(2, '0');
    if (secondsEl) secondsEl.textContent = String(seconds).padStart(2, '0');
}

// ============================================================
// STAT COUNTERS
// ============================================================

function initStatCounters() {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                animateCounter(entry.target);
                observer.unobserve(entry.target);
            }
        });
    }, { threshold: 0.5 });
    
    document.querySelectorAll('.stat-number[data-count], .stat-value[data-count]').forEach(el => {
        observer.observe(el);
    });
}

function animateCounter(element) {
    const target = parseInt(element.dataset.count);
    const suffix = element.dataset.suffix || '';
    const duration = 2000;
    const start = performance.now();
    
    function update(currentTime) {
        const elapsed = currentTime - start;
        const progress = Math.min(elapsed / duration, 1);
        
        // Easing function
        const easeOut = 1 - Math.pow(1 - progress, 3);
        const current = Math.floor(easeOut * target);
        
        element.textContent = current.toLocaleString() + suffix;
        
        if (progress < 1) {
            requestAnimationFrame(update);
        } else {
            element.textContent = target.toLocaleString() + suffix;
        }
    }
    
    requestAnimationFrame(update);
}

// ============================================================
// MOBILE MENU
// ============================================================

function initMobileMenu() {
    // Close menu when clicking outside
    document.addEventListener('click', (e) => {
        const mobileMenu = document.getElementById('mobileMenu');
        const menuBtn = document.getElementById('mobileMenuBtn');
        
        if (mobileMenu && mobileMenu.classList.contains('open')) {
            if (!mobileMenu.contains(e.target) && !menuBtn.contains(e.target)) {
                mobileMenu.classList.remove('open');
            }
        }
    });
}

function toggleMobileMenu() {
    const mobileMenu = document.getElementById('mobileMenu');
    if (mobileMenu) {
        mobileMenu.classList.toggle('open');
    }
}

// ============================================================
// FILTER SYSTEM
// ============================================================

function initFilterSystem() {
    const filterBtns = document.querySelectorAll('.filter-btn[data-category]');
    const searchInput = document.getElementById('searchInput');
    const sortSelect = document.getElementById('sortSelect');
    const dealsGrid = document.getElementById('dealsGrid');
    
    if (!dealsGrid) return;
    
    let currentCategory = '';
    let currentSearch = '';
    let currentSort = 'newest';
    
    filterBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            filterBtns.forEach(b => b.classList.remove('active'));
            this.classList.add('active');
            currentCategory = this.dataset.category;
            filterDeals();
        });
    });
    
    if (searchInput) {
        let debounceTimer;
        searchInput.addEventListener('input', function() {
            clearTimeout(debounceTimer);
            debounceTimer = setTimeout(() => {
                currentSearch = this.value.toLowerCase();
                filterDeals();
            }, 300);
        });
    }
    
    if (sortSelect) {
        sortSelect.addEventListener('change', function() {
            currentSort = this.value;
            filterDeals();
        });
    }
    
    function filterDeals() {
        const cards = dealsGrid.querySelectorAll('.deal-card');
        let visibleCards = [];
        
        cards.forEach(card => {
            const category = card.dataset.category;
            const title = card.querySelector('.deal-title')?.textContent.toLowerCase() || '';
            
            const matchesCategory = !currentCategory || category === currentCategory;
            const matchesSearch = !currentSearch || title.includes(currentSearch);
            
            if (matchesCategory && matchesSearch) {
                card.style.display = '';
                visibleCards.push(card);
            } else {
                card.style.display = 'none';
            }
        });
        
        // Animate visible cards
        visibleCards.forEach((card, index) => {
            card.style.opacity = '0';
            card.style.transform = 'translateY(20px)';
            
            setTimeout(() => {
                card.style.transition = 'all 0.3s ease';
                card.style.opacity = '1';
                card.style.transform = 'translateY(0)';
            }, index * 50);
        });
    }
}

// ============================================================
// JOIN DEAL
// ============================================================

async function joinDeal(dealId) {
    // Check if user is logged in
    try {
        const authResponse = await fetch('/api/check-auth');
        const authData = await authResponse.json();
        
        if (!authData.authenticated) {
            showLoginModal();
            return;
        }
    } catch (error) {
        showLoginModal();
        return;
    }
    
    // Check localStorage for device token (prevent duplicate devices)
    const deviceToken = localStorage.getItem(`safqa_joined_${dealId}`);
    if (deviceToken) {
        showToast('لقد انضممت لهذه الصفقة من هذا الجهاز مسبقاً', 'error');
        return;
    }
    
    // Join the deal
    try {
        const response = await fetch('/api/join-deal', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-Requested-With': 'XMLHttpRequest'
            },
            body: JSON.stringify({ campaign_id: dealId })
        });
        
        const data = await response.json();
        
        if (data.success) {
            // Save device token
            localStorage.setItem(`safqa_joined_${dealId}`, Date.now().toString());
            
            // Update UI
            const countEl = document.getElementById('currentCount');
            if (countEl) {
                animateNumberChange(countEl, data.new_count);
            }
            
            // Update progress bar
            const progressFill = document.querySelector('.progress-fill');
            if (progressFill && data.target) {
                const percent = (data.new_count / data.target) * 100;
                progressFill.style.width = `${percent}%`;
            }
            
            // Show success overlay
            showSuccessOverlay(data.product_name);
        } else {
            showToast(data.message, 'error');
        }
    } catch (error) {
        showToast('حدث خطأ، حاول مرة أخرى', 'error');
    }
}

function animateNumberChange(element, newValue) {
    const oldValue = parseInt(element.textContent);
    const diff = newValue - oldValue;
    const steps = 20;
    const stepValue = diff / steps;
    let current = oldValue;
    let step = 0;
    
    const interval = setInterval(() => {
        step++;
        current += stepValue;
        element.textContent = Math.round(current);
        
        if (step >= steps) {
            clearInterval(interval);
            element.textContent = newValue;
        }
    }, 30);
}

// ============================================================
// MODALS
// ============================================================

function showLoginModal() {
    const modal = document.getElementById('loginRequiredModal');
    if (modal) {
        modal.classList.add('open');
    }
}

function closeLoginModal() {
    const modal = document.getElementById('loginRequiredModal');
    if (modal) {
        modal.classList.remove('open');
    }
}

// ============================================================
// SUCCESS OVERLAY
// ============================================================

function showSuccessOverlay(productName) {
    const overlay = document.getElementById('successOverlay');
    const productNameEl = document.getElementById('successProductName');
    
    if (overlay) {
        if (productNameEl) {
            productNameEl.textContent = productName || '';
        }
        
        overlay.classList.add('open');
        createConfetti();
    }
}

function closeSuccessOverlay() {
    const overlay = document.getElementById('successOverlay');
    if (overlay) {
        overlay.classList.remove('open');
    }
}

function createConfetti() {
    const container = document.getElementById('confettiContainer');
    if (!container) return;
    
    container.innerHTML = '';
    const colors = ['#00E5FF', '#18F0C8', '#F5C542', '#7C3AED', '#EF4444'];
    
    for (let i = 0; i < 50; i++) {
        const confetti = document.createElement('div');
        confetti.className = 'confetti';
        confetti.style.left = `${Math.random() * 100}%`;
        confetti.style.backgroundColor = colors[Math.floor(Math.random() * colors.length)];
        confetti.style.animationDelay = `${Math.random() * 0.5}s`;
        confetti.style.animationDuration = `${2 + Math.random() * 2}s`;
        container.appendChild(confetti);
    }
}

// ============================================================
// TOAST NOTIFICATIONS
// ============================================================

function showToast(message, type = 'success') {
    // Remove existing toasts
    document.querySelectorAll('.toast').forEach(t => t.remove());
    
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.textContent = message;
    document.body.appendChild(toast);
    
    // Show toast
    setTimeout(() => toast.classList.add('show'), 10);
    
    // Hide after 3 seconds
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, 3000);
}

// ============================================================
// UTILITIES
// ============================================================

// Smooth scroll to element
function scrollToElement(selector) {
    const element = document.querySelector(selector);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
}

// Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('ar-LY', {
        style: 'decimal',
        minimumFractionDigits: 0
    }).format(amount) + ' د.ل';
}

// Debounce function
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Close modals on escape key
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
        closeLoginModal();
        closeSuccessOverlay();
    }
});

// Close modals on overlay click
document.querySelectorAll('.modal-overlay').forEach(overlay => {
    overlay.addEventListener('click', (e) => {
        if (e.target === overlay) {
            overlay.classList.remove('open');
        }
    });
});
