/**
 * ╔═══════════════════════════════════════════════════════════════════════════════╗
 * ║                     صفقة SAFQA - Main JavaScript                              ║
 * ║         SPA Router | Animations | API | RTL/LTR | Intro                       ║
 * ╚═══════════════════════════════════════════════════════════════════════════════╝
 */

// ══════════════════════════════════════════════════════════════════════════════
// STATE
// ══════════════════════════════════════════════════════════════════════════════

const state = {
    user: null,
    lang: localStorage.getItem('safqa_lang') || 'ar',
    currentPage: 'home',
    campaigns: [],
    categories: [],
    stats: null,
    introSeen: localStorage.getItem('safqa_intro_seen') === 'true'
};

// ══════════════════════════════════════════════════════════════════════════════
// TRANSLATIONS
// ══════════════════════════════════════════════════════════════════════════════

const translations = {
    ar: {
        // Nav
        home: 'الرئيسية',
        hotDeals: 'صفقات ملتهبة',
        categories: 'التصنيفات',
        myDeals: 'صفقاتي',
        support: 'الدعم',
        about: 'من نحن',
        login: 'دخول',
        register: 'إنشاء حساب',
        logout: 'خروج',
        
        // Hero
        heroBadge: '🔥 أفضل العروض الجماعية',
        heroTitle: 'أهلاً بك في',
        heroTitleHighlight: 'صفقة',
        heroSubtitle: 'كل ما زاد العدد، قل السعر. انضم للصفقات الجماعية واحصل على أفضل الأسعار!',
        heroCta: 'اكتشف الصفقات',
        
        // Stats
        activeDeals: 'صفقة نشطة',
        completedDeals: 'صفقة مكتملة',
        totalUsers: 'مستخدم مسجل',
        avgSaving: '% متوسط التوفير',
        
        // Deals
        joinNow: 'انضم الآن',
        joined: 'مشترك',
        target: 'الهدف',
        remaining: 'متبقي',
        participants: 'مشترك',
        daysLeft: 'يوم',
        hoursLeft: 'ساعة',
        minutesLeft: 'دقيقة',
        endingSoon: 'ينتهي قريباً',
        hot: 'ملتهبة',
        
        // Motivational messages
        motivational: [
            '🔥 هانت.. خلاص قربنا من العدد المنشود!',
            '🚀 باقي شوية ونفعل الصفقة!',
            '💥 زيد خوتك.. كل ما زاد العدد السعر يطيح!',
            '⭐ أنت على وشك توفير مبلغ كبير!',
            '🎯 فاضل شوية ونحقق الهدف!'
        ],
        
        // Auth
        firstName: 'الاسم الأول',
        lastName: 'اسم العائلة',
        email: 'البريد الإلكتروني',
        phone: 'رقم الهاتف',
        password: 'كلمة المرور',
        confirmPassword: 'تأكيد كلمة المرور',
        registerBtn: 'إنشاء حساب',
        loginBtn: 'تسجيل الدخول',
        authVisualTitle: 'انضم لمجتمع صفقة',
        authFeature1: 'وفر حتى 40% على مشترياتك',
        authFeature2: 'انضم لصفقات جماعية حصرية',
        authFeature3: 'استلم منتجك بأمان وسرعة',
        authFeature4: 'ضمان استرداد الأموال',
        
        // Success
        successTitle: 'تم التسجيل بنجاح! 🎉',
        successMessage: 'أنت الآن جزء من هذه الصفقة الرائعة',
        exploreMore: 'استكشف باقي الصفقات',
        
        // Login prompt
        loginRequired: 'سجل دخولك أولاً',
        loginRequiredMsg: 'للانضمام للصفقات والاستفادة من العروض، يرجى تسجيل الدخول أو إنشاء حساب جديد',
        loginNow: 'تسجيل الدخول',
        
        // Payment
        paymentMethods: 'طرق الدفع',
        sadad: 'سداد',
        card: 'بطاقة بنكية',
        cash: 'الدفع عند الاستلام',
        
        // My Deals
        myDealsTitle: 'صفقاتي',
        all: 'الكل',
        active: 'نشطة',
        processing: 'قيد التنفيذ',
        completed: 'مكتملة',
        refunded: 'مسترجعة',
        noDeals: 'لا توجد صفقات',
        noDealsMsg: 'لم تنضم لأي صفقة بعد. ابدأ الآن!',
        
        // Support
        supportTitle: 'مركز الدعم',
        supportSubtitle: 'كيف يمكننا مساعدتك اليوم؟',
        searchFaq: 'ابحث في الأسئلة الشائعة...',
        faqCategories: {
            all: 'الكل',
            payments: 'الدفع',
            joining: 'الانضمام',
            refunds: 'الاسترجاع',
            delivery: 'التوصيل',
            account: 'الحساب',
            security: 'الأمان',
            contact: 'التواصل'
        },
        createTicket: 'إرسال استفسار',
        ticketSubject: 'الموضوع',
        ticketCategory: 'التصنيف',
        ticketMessage: 'رسالتك',
        sendTicket: 'إرسال',
        
        // About
        aboutTitle: 'من نحن',
        aboutSubtitle: 'قصة صفقة.. من الفكرة إلى الواقع',
        
        // Categories
        allCategories: 'جميع التصنيفات',
        electronics: 'إلكترونيات',
        phones: 'هواتف ذكية',
        gaming: 'ألعاب وترفيه',
        home: 'أجهزة منزلية',
        beauty: 'عناية وجمال',
        sports: 'رياضة ولياقة',
        car: 'إكسسوارات السيارات',
        
        // Sort
        sortDefault: 'الافتراضي',
        sortEnding: 'ينتهي قريباً',
        sortDiscount: 'أعلى خصم',
        sortPopular: 'الأكثر شعبية',
        
        // How it works
        howItWorks: 'كيف تعمل صفقة؟',
        step1Title: 'اختر صفقتك',
        step1Desc: 'تصفح الصفقات المتاحة واختر ما يناسبك',
        step2Title: 'انضم للمجموعة',
        step2Desc: 'كلما زاد عدد المشتركين، انخفض السعر',
        step3Title: 'أكمل الدفع',
        step3Desc: 'ادفع فقط عند اكتمال العدد المطلوب',
        step4Title: 'استلم منتجك',
        step4Desc: 'نوصله لباب بيتك بأمان وسرعة',
        
        // Footer
        footerDesc: 'منصة صفقة للشراء الجماعي - وفر أكثر مع كل صفقة!',
        quickLinks: 'روابط سريعة',
        customerService: 'خدمة العملاء',
        legal: 'قانوني',
        privacyPolicy: 'سياسة الخصوصية',
        termsOfService: 'شروط الخدمة',
        copyright: '© 2024 صفقة. جميع الحقوق محفوظة.',
        
        // Currency
        currency: 'د.ل',
        
        // Chat
        chatTitle: 'المحادثة المباشرة',
        chatWelcome: 'مرحباً! كيف يمكنني مساعدتك؟',
        chatPlaceholder: 'اكتب رسالتك...',
        
        // Skip
        skip: 'تخطي'
    },
    en: {
        // Nav
        home: 'Home',
        hotDeals: 'Hot Deals',
        categories: 'Categories',
        myDeals: 'My Deals',
        support: 'Support',
        about: 'About',
        login: 'Login',
        register: 'Register',
        logout: 'Logout',
        
        // Hero
        heroBadge: '🔥 Best Group Deals',
        heroTitle: 'Welcome to',
        heroTitleHighlight: 'SAFQA',
        heroSubtitle: 'The more people join, the lower the price. Join group deals and get the best prices!',
        heroCta: 'Explore Deals',
        
        // Stats
        activeDeals: 'Active Deals',
        completedDeals: 'Completed Deals',
        totalUsers: 'Registered Users',
        avgSaving: '% Avg. Savings',
        
        // Deals
        joinNow: 'Join Now',
        joined: 'joined',
        target: 'Target',
        remaining: 'remaining',
        participants: 'participants',
        daysLeft: 'days',
        hoursLeft: 'hours',
        minutesLeft: 'min',
        endingSoon: 'Ending Soon',
        hot: 'HOT',
        
        // Motivational messages
        motivational: [
            '🔥 Almost there! We are so close to the goal!',
            '🚀 Just a few more to unlock the deal!',
            '💥 Share with friends - more people = lower price!',
            '⭐ You are about to save big!',
            '🎯 A few more and we hit the target!'
        ],
        
        // Auth
        firstName: 'First Name',
        lastName: 'Last Name',
        email: 'Email',
        phone: 'Phone Number',
        password: 'Password',
        confirmPassword: 'Confirm Password',
        registerBtn: 'Create Account',
        loginBtn: 'Login',
        authVisualTitle: 'Join the SAFQA Community',
        authFeature1: 'Save up to 40% on purchases',
        authFeature2: 'Join exclusive group deals',
        authFeature3: 'Fast and secure delivery',
        authFeature4: 'Money-back guarantee',
        
        // Success
        successTitle: 'Successfully Joined! 🎉',
        successMessage: 'You are now part of this amazing deal',
        exploreMore: 'Explore More Deals',
        
        // Login prompt
        loginRequired: 'Login Required',
        loginRequiredMsg: 'To join deals and enjoy offers, please login or create a new account',
        loginNow: 'Login Now',
        
        // Payment
        paymentMethods: 'Payment Methods',
        sadad: 'SADAD',
        card: 'Bank Card',
        cash: 'Cash on Delivery',
        
        // My Deals
        myDealsTitle: 'My Deals',
        all: 'All',
        active: 'Active',
        processing: 'Processing',
        completed: 'Completed',
        refunded: 'Refunded',
        noDeals: 'No Deals Yet',
        noDealsMsg: 'You haven\'t joined any deals yet. Start now!',
        
        // Support
        supportTitle: 'Support Center',
        supportSubtitle: 'How can we help you today?',
        searchFaq: 'Search FAQs...',
        faqCategories: {
            all: 'All',
            payments: 'Payments',
            joining: 'Joining',
            refunds: 'Refunds',
            delivery: 'Delivery',
            account: 'Account',
            security: 'Security',
            contact: 'Contact'
        },
        createTicket: 'Submit Inquiry',
        ticketSubject: 'Subject',
        ticketCategory: 'Category',
        ticketMessage: 'Your Message',
        sendTicket: 'Send',
        
        // About
        aboutTitle: 'About Us',
        aboutSubtitle: 'The SAFQA Story - From Idea to Reality',
        
        // Categories
        allCategories: 'All Categories',
        electronics: 'Electronics',
        phones: 'Smartphones',
        gaming: 'Gaming',
        home: 'Home Appliances',
        beauty: 'Beauty & Care',
        sports: 'Sports & Fitness',
        car: 'Car Accessories',
        
        // Sort
        sortDefault: 'Default',
        sortEnding: 'Ending Soon',
        sortDiscount: 'Highest Discount',
        sortPopular: 'Most Popular',
        
        // How it works
        howItWorks: 'How SAFQA Works',
        step1Title: 'Choose Your Deal',
        step1Desc: 'Browse available deals and pick what suits you',
        step2Title: 'Join the Group',
        step2Desc: 'More participants = lower price for everyone',
        step3Title: 'Complete Payment',
        step3Desc: 'Pay only when the target is reached',
        step4Title: 'Receive Your Product',
        step4Desc: 'We deliver safely to your doorstep',
        
        // Footer
        footerDesc: 'SAFQA Group Buying Platform - Save more with every deal!',
        quickLinks: 'Quick Links',
        customerService: 'Customer Service',
        legal: 'Legal',
        privacyPolicy: 'Privacy Policy',
        termsOfService: 'Terms of Service',
        copyright: '© 2024 SAFQA. All rights reserved.',
        
        // Currency
        currency: 'LYD',
        
        // Chat
        chatTitle: 'Live Chat',
        chatWelcome: 'Hello! How can I help you?',
        chatPlaceholder: 'Type your message...',
        
        // Skip
        skip: 'Skip'
    }
};

// ══════════════════════════════════════════════════════════════════════════════
// HELPERS
// ══════════════════════════════════════════════════════════════════════════════

function t(key) {
    const keys = key.split('.');
    let value = translations[state.lang];
    for (const k of keys) {
        value = value?.[k];
    }
    return value || key;
}

function formatPrice(price) {
    return `${price.toLocaleString()} ${t('currency')}`;
}

function formatCountdown(seconds) {
    if (seconds <= 0) return t('endingSoon');
    
    const days = Math.floor(seconds / 86400);
    const hours = Math.floor((seconds % 86400) / 3600);
    const minutes = Math.floor((seconds % 3600) / 60);
    
    if (days > 0) {
        return `${days} ${t('daysLeft')}`;
    } else if (hours > 0) {
        return `${hours} ${t('hoursLeft')}`;
    } else {
        return `${minutes} ${t('minutesLeft')}`;
    }
}

function getCategoryIcon(category) {
    const icons = {
        'إلكترونيات': '💻',
        'هواتف ذكية': '📱',
        'ألعاب وترفيه': '🎮',
        'أجهزة منزلية': '🏠',
        'عناية وجمال': '✨',
        'رياضة ولياقة': '💪',
        'إكسسوارات السيارات': '🚗'
    };
    return icons[category] || '📦';
}

function getMotivationalMessage(progress) {
    const messages = t('motivational');
    const index = Math.min(Math.floor(progress / 20), messages.length - 1);
    return messages[index];
}

// ══════════════════════════════════════════════════════════════════════════════
// API
// ══════════════════════════════════════════════════════════════════════════════

const api = {
    async get(url) {
        const res = await fetch(url);
        return res.json();
    },
    
    async post(url, data) {
        const res = await fetch(url, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        return { ok: res.ok, data: await res.json() };
    }
};

// ══════════════════════════════════════════════════════════════════════════════
// INTRO/SPLASH
// ══════════════════════════════════════════════════════════════════════════════

function initIntro() {
    const introOverlay = document.getElementById('intro-overlay');
    if (!introOverlay) return;
    
    if (state.introSeen) {
        introOverlay.classList.add('hidden');
        return;
    }
    
    // Animate text lines (ALWAYS LTR from left)
    const textLines = introOverlay.querySelectorAll('.intro-text-line');
    textLines.forEach((line, i) => {
        setTimeout(() => {
            line.classList.add('animate');
        }, 500 + (i * 1000));
    });
    
    // Try to play video
    const video = introOverlay.querySelector('video');
    if (video) {
        video.play().catch(() => {});
    }
    
    // Auto-skip after 8 seconds
    setTimeout(() => {
        skipIntro();
    }, 8000);
    
    // Skip button
    const skipBtn = introOverlay.querySelector('.intro-skip-btn');
    if (skipBtn) {
        skipBtn.addEventListener('click', skipIntro);
    }
}

function skipIntro() {
    const introOverlay = document.getElementById('intro-overlay');
    if (!introOverlay || introOverlay.classList.contains('hidden')) return;
    
    introOverlay.classList.add('hidden');
    localStorage.setItem('safqa_intro_seen', 'true');
    state.introSeen = true;
}

// ══════════════════════════════════════════════════════════════════════════════
// LANGUAGE
// ══════════════════════════════════════════════════════════════════════════════

function setLanguage(lang) {
    state.lang = lang;
    localStorage.setItem('safqa_lang', lang);
    document.body.dir = lang === 'ar' ? 'rtl' : 'ltr';
    
    // Update lang toggle
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.lang === lang);
    });
    
    // Re-render current page
    renderCurrentPage();
}

// ══════════════════════════════════════════════════════════════════════════════
// AUTHENTICATION
// ══════════════════════════════════════════════════════════════════════════════

async function checkAuth() {
    try {
        const data = await api.get('/api/me');
        if (data.authenticated) {
            state.user = data.user;
        }
    } catch (e) {
        console.error('Auth check failed:', e);
    }
}

function showAuthModal(tab = 'login') {
    const modal = document.getElementById('auth-modal');
    if (!modal) return;
    
    modal.classList.add('show');
    document.body.style.overflow = 'hidden';
    
    // Set active tab
    document.querySelectorAll('.auth-tab').forEach(t => {
        t.classList.toggle('active', t.dataset.tab === tab);
    });
    document.querySelectorAll('.auth-form').forEach(f => {
        f.classList.toggle('active', f.id === `${tab}-form`);
    });
}

function hideAuthModal() {
    const modal = document.getElementById('auth-modal');
    if (modal) {
        modal.classList.remove('show');
        document.body.style.overflow = '';
    }
}

async function handleRegister(e) {
    e.preventDefault();
    const form = e.target;
    const btn = form.querySelector('button[type="submit"]');
    
    // Clear errors
    form.querySelectorAll('.form-error').forEach(el => el.remove());
    form.querySelectorAll('input.error').forEach(el => el.classList.remove('error'));
    
    const data = {
        first_name: form.first_name.value.trim(),
        last_name: form.last_name.value.trim(),
        email: form.email.value.trim(),
        phone: form.phone.value.trim(),
        password: form.password.value
    };
    
    btn.disabled = true;
    btn.innerHTML = '<span class="loading-spinner"></span>';
    
    const { ok, data: result } = await api.post('/api/register', data);
    
    btn.disabled = false;
    btn.textContent = t('registerBtn');
    
    if (ok && result.success) {
        state.user = result.user;
        hideAuthModal();
        showToast(result.message, 'success');
        renderCurrentPage();
        
        // Confetti!
        createConfetti();
    } else {
        if (result.errors) {
            result.errors.forEach(err => {
                const input = form.querySelector(`[name="${err.field}"]`);
                if (input) {
                    input.classList.add('error');
                    const errorEl = document.createElement('div');
                    errorEl.className = 'form-error';
                    errorEl.textContent = err.message;
                    input.parentNode.appendChild(errorEl);
                }
            });
        } else {
            showToast(result.error || 'حدث خطأ', 'error');
        }
    }
}

async function handleLogin(e) {
    e.preventDefault();
    const form = e.target;
    const btn = form.querySelector('button[type="submit"]');
    
    const data = {
        email: form.email.value.trim(),
        password: form.password.value
    };
    
    btn.disabled = true;
    btn.innerHTML = '<span class="loading-spinner"></span>';
    
    const { ok, data: result } = await api.post('/api/login', data);
    
    btn.disabled = false;
    btn.textContent = t('loginBtn');
    
    if (ok && result.success) {
        state.user = result.user;
        hideAuthModal();
        showToast(result.message, 'success');
        renderCurrentPage();
    } else {
        showToast(result.error || 'حدث خطأ', 'error');
    }
}

async function handleLogout() {
    await api.post('/api/logout', {});
    state.user = null;
    showToast(state.lang === 'ar' ? 'تم تسجيل الخروج' : 'Logged out', 'success');
    navigate('home');
}

function showLoginPrompt() {
    const prompt = document.getElementById('login-prompt');
    if (prompt) {
        prompt.classList.add('show');
        document.body.style.overflow = 'hidden';
    }
}

function hideLoginPrompt() {
    const prompt = document.getElementById('login-prompt');
    if (prompt) {
        prompt.classList.remove('show');
        document.body.style.overflow = '';
    }
}

// ══════════════════════════════════════════════════════════════════════════════
// DEALS
// ══════════════════════════════════════════════════════════════════════════════

async function loadCampaigns(options = {}) {
    const params = new URLSearchParams();
    if (options.category && options.category !== 'all') params.append('category', options.category);
    if (options.is_hot) params.append('is_hot', '1');
    if (options.sort) params.append('sort', options.sort);
    if (options.status) params.append('status', options.status);
    
    const data = await api.get(`/api/campaigns?${params}`);
    state.campaigns = data;
    return data;
}

async function loadStats() {
    state.stats = await api.get('/api/stats');
    return state.stats;
}

async function loadCategories() {
    state.categories = await api.get('/api/categories');
    return state.categories;
}

function renderDealCard(deal, isHot = false) {
    const timeRemaining = deal.time_remaining;
    const isEndingSoon = timeRemaining < 86400; // Less than 24 hours
    
    return `
        <div class="deal-card ${deal.is_hot ? 'hot' : ''}" data-id="${deal.id}" onclick="showDealModal(${deal.id})">
            <div class="deal-image">
                ${deal.image}
                <div class="deal-badges">
                    <div>
                        ${deal.is_hot ? `<span class="badge hot">🔥 ${t('hot')}</span>` : ''}
                    </div>
                    <span class="badge discount">-${deal.discount}%</span>
                </div>
            </div>
            <div class="deal-content">
                <div class="deal-category">${getCategoryIcon(deal.category)} ${deal.category}</div>
                <h3 class="deal-name">${deal.name}</h3>
                <div class="deal-prices">
                    <span class="deal-price">${formatPrice(deal.deal_price)}</span>
                    <span class="deal-original-price">${formatPrice(deal.original_price)}</span>
                </div>
                <div class="deal-progress">
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: ${deal.progress}%"></div>
                    </div>
                    <div class="deal-stats">
                        <span>${deal.current} ${t('joined')}</span>
                        <span>${t('target')}: ${deal.target}</span>
                    </div>
                </div>
                <div class="deal-countdown ${isEndingSoon ? 'urgent' : ''}">
                    ⏱️ ${formatCountdown(timeRemaining)}
                </div>
            </div>
        </div>
    `;
}

async function showDealModal(dealId) {
    const deal = await api.get(`/api/campaigns/${dealId}`);
    
    const modal = document.getElementById('deal-modal');
    const content = modal.querySelector('.deal-modal-content');
    
    content.innerHTML = `
        <button class="modal-close" onclick="hideDealModal()">✕</button>
        <div class="deal-modal-header">
            <div class="deal-modal-image">${deal.image}</div>
            <div class="deal-modal-info">
                <div class="deal-modal-category">${getCategoryIcon(deal.category)} ${deal.category}</div>
                <h2 class="deal-modal-name">${deal.name}</h2>
                <div class="deal-modal-prices">
                    <span class="deal-modal-price">${formatPrice(deal.deal_price)}</span>
                    <span class="deal-modal-original">${formatPrice(deal.original_price)}</span>
                    <span class="deal-modal-discount">-${deal.discount}%</span>
                </div>
            </div>
        </div>
        <div class="deal-modal-body">
            <div class="deal-progress-section">
                <div class="progress-header">
                    <span class="progress-current">${deal.current} ${t('participants')}</span>
                    <span class="progress-target">${t('target')}: ${deal.target}</span>
                </div>
                <div class="progress-bar-large">
                    <div class="progress-fill" style="width: ${deal.progress}%"></div>
                </div>
                <div class="motivational-message">${getMotivationalMessage(deal.progress)}</div>
            </div>
            
            <div class="countdown-section">
                <div class="countdown-item">
                    <div class="countdown-value" id="countdown-days">--</div>
                    <div class="countdown-label">${t('daysLeft')}</div>
                </div>
                <div class="countdown-item">
                    <div class="countdown-value" id="countdown-hours">--</div>
                    <div class="countdown-label">${t('hoursLeft')}</div>
                </div>
                <div class="countdown-item">
                    <div class="countdown-value" id="countdown-minutes">--</div>
                    <div class="countdown-label">${t('minutesLeft')}</div>
                </div>
            </div>
            
            <div class="payment-methods">
                <h4>${t('paymentMethods')}</h4>
                <div class="payment-options">
                    <div class="payment-option selected">
                        <div class="icon">💳</div>
                        <div class="name">${t('sadad')}</div>
                    </div>
                    <div class="payment-option">
                        <div class="icon">💳</div>
                        <div class="name">${t('card')}</div>
                    </div>
                    <div class="payment-option">
                        <div class="icon">💵</div>
                        <div class="name">${t('cash')}</div>
                    </div>
                </div>
            </div>
            
            <p style="color: var(--text-secondary); margin-top: 16px; line-height: 1.7;">
                ${deal.description || ''}
            </p>
            
            <button class="join-btn ${deal.user_joined ? 'joined' : ''}" 
                    onclick="joinDeal(${deal.id})" 
                    ${deal.user_joined ? 'disabled' : ''}>
                ${deal.user_joined ? '✓ ' + t('joined') : t('joinNow') + ' - ' + formatPrice(deal.deal_price)}
            </button>
        </div>
    `;
    
    modal.classList.add('show');
    document.body.style.overflow = 'hidden';
    
    // Start countdown
    startDealCountdown(deal.time_remaining);
    
    // Payment option selection
    content.querySelectorAll('.payment-option').forEach(opt => {
        opt.addEventListener('click', () => {
            content.querySelectorAll('.payment-option').forEach(o => o.classList.remove('selected'));
            opt.classList.add('selected');
        });
    });
}

function hideDealModal() {
    const modal = document.getElementById('deal-modal');
    if (modal) {
        modal.classList.remove('show');
        document.body.style.overflow = '';
    }
    if (window.countdownInterval) {
        clearInterval(window.countdownInterval);
    }
}

function startDealCountdown(seconds) {
    if (window.countdownInterval) {
        clearInterval(window.countdownInterval);
    }
    
    let remaining = seconds;
    
    function update() {
        const days = Math.floor(remaining / 86400);
        const hours = Math.floor((remaining % 86400) / 3600);
        const minutes = Math.floor((remaining % 3600) / 60);
        
        const daysEl = document.getElementById('countdown-days');
        const hoursEl = document.getElementById('countdown-hours');
        const minutesEl = document.getElementById('countdown-minutes');
        
        if (daysEl) daysEl.textContent = days.toString().padStart(2, '0');
        if (hoursEl) hoursEl.textContent = hours.toString().padStart(2, '0');
        if (minutesEl) minutesEl.textContent = minutes.toString().padStart(2, '0');
        
        remaining--;
        if (remaining < 0) {
            clearInterval(window.countdownInterval);
        }
    }
    
    update();
    window.countdownInterval = setInterval(update, 1000);
}

async function joinDeal(dealId) {
    if (!state.user) {
        showLoginPrompt();
        return;
    }
    
    const btn = document.querySelector('.join-btn');
    btn.disabled = true;
    btn.innerHTML = '<span class="loading-spinner"></span>';
    
    const deviceToken = localStorage.getItem('safqa_device_token') || Math.random().toString(36).slice(2);
    localStorage.setItem('safqa_device_token', deviceToken);
    
    const { ok, data } = await api.post(`/api/campaigns/${dealId}/join`, { device_token: deviceToken });
    
    if (ok && data.success) {
        hideDealModal();
        showSuccessOverlay();
    } else {
        btn.disabled = false;
        btn.textContent = t('joinNow');
        
        if (data.code === 'AUTH_REQUIRED') {
            showLoginPrompt();
        } else {
            showToast(data.error || 'حدث خطأ', 'error');
        }
    }
}

// ══════════════════════════════════════════════════════════════════════════════
// SUCCESS OVERLAY
// ══════════════════════════════════════════════════════════════════════════════

function showSuccessOverlay() {
    const overlay = document.getElementById('success-overlay');
    if (overlay) {
        overlay.classList.add('show');
        document.body.style.overflow = 'hidden';
        createConfetti();
    }
}

function hideSuccessOverlay() {
    const overlay = document.getElementById('success-overlay');
    if (overlay) {
        overlay.classList.remove('show');
        document.body.style.overflow = '';
    }
    navigate('home');
}

// ══════════════════════════════════════════════════════════════════════════════
// CONFETTI
// ══════════════════════════════════════════════════════════════════════════════

function createConfetti() {
    const canvas = document.getElementById('confetti-canvas');
    if (!canvas) return;
    
    const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
    
    const particles = [];
    const colors = ['#00E5FF', '#18F0C8', '#F5C542', '#7C3AED', '#FF6B6B', '#FFD166'];
    
    for (let i = 0; i < 150; i++) {
        particles.push({
            x: Math.random() * canvas.width,
            y: Math.random() * canvas.height - canvas.height,
            vx: (Math.random() - 0.5) * 3,
            vy: Math.random() * 4 + 2,
            color: colors[Math.floor(Math.random() * colors.length)],
            size: Math.random() * 8 + 4,
            rotation: Math.random() * 360,
            rotationSpeed: (Math.random() - 0.5) * 10
        });
    }
    
    let frame = 0;
    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        
        particles.forEach(p => {
            p.x += p.vx;
            p.y += p.vy;
            p.rotation += p.rotationSpeed;
            p.vy += 0.1;
            
            ctx.save();
            ctx.translate(p.x, p.y);
            ctx.rotate(p.rotation * Math.PI / 180);
            ctx.fillStyle = p.color;
            ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size);
            ctx.restore();
        });
        
        frame++;
        if (frame < 200) {
            requestAnimationFrame(animate);
        } else {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
    }
    
    animate();
}

// ══════════════════════════════════════════════════════════════════════════════
// TOAST
// ══════════════════════════════════════════════════════════════════════════════

function showToast(message, type = 'success') {
    const container = document.getElementById('toast-container') || createToastContainer();
    
    const toast = document.createElement('div');
    toast.className = `toast ${type}`;
    toast.innerHTML = `
        <span class="toast-icon">${type === 'success' ? '✓' : '✕'}</span>
        <span class="toast-message">${message}</span>
    `;
    
    container.appendChild(toast);
    
    setTimeout(() => {
        toast.style.animation = 'toastIn 0.3s ease reverse';
        setTimeout(() => toast.remove(), 300);
    }, 4000);
}

function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toast-container';
    container.className = 'toast-container';
    document.body.appendChild(container);
    return container;
}

// ══════════════════════════════════════════════════════════════════════════════
// NAVIGATION
// ══════════════════════════════════════════════════════════════════════════════

function navigate(page) {
    state.currentPage = page;
    window.history.pushState({ page }, '', `/${page === 'home' ? '' : page}`);
    renderCurrentPage();
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

function renderCurrentPage() {
    const mainContent = document.getElementById('main-content');
    if (!mainContent) return;
    
    // Update nav
    updateNav();
    
    // Render based on page
    switch (state.currentPage) {
        case 'home':
            renderHomePage(mainContent);
            break;
        case 'hot-deals':
            renderHotDealsPage(mainContent);
            break;
        case 'categories':
            renderCategoriesPage(mainContent);
            break;
        case 'my-deals':
            renderMyDealsPage(mainContent);
            break;
        case 'support':
            renderSupportPage(mainContent);
            break;
        case 'about':
            renderAboutPage(mainContent);
            break;
        default:
            renderHomePage(mainContent);
    }
}

function updateNav() {
    const navContainer = document.querySelector('.nav-left');
    const authContainer = document.querySelector('.nav-right');
    if (!navContainer || !authContainer) return;
    
    // Update nav links active state
    document.querySelectorAll('.nav-link').forEach(link => {
        const page = link.dataset.page;
        link.classList.toggle('active', page === state.currentPage);
        link.textContent = t(page === 'home' ? 'home' : page === 'hot-deals' ? 'hotDeals' : page === 'my-deals' ? 'myDeals' : page);
    });
    
    // Update auth section
    if (state.user) {
        authContainer.innerHTML = `
            <div class="user-dropdown">
                <button class="user-btn">
                    <div class="user-avatar">${state.user.first_name.charAt(0)}</div>
                    <span>${state.user.first_name}</span>
                </button>
                <div class="dropdown-menu">
                    <a href="#" class="dropdown-item" onclick="event.preventDefault(); navigate('my-deals')">
                        📦 ${t('myDeals')}
                    </a>
                    <a href="#" class="dropdown-item danger" onclick="event.preventDefault(); handleLogout()">
                        🚪 ${t('logout')}
                    </a>
                </div>
            </div>
        `;
    } else {
        authContainer.innerHTML = `
            <button class="nav-auth-btn login" onclick="showAuthModal('login')">${t('login')}</button>
            <button class="nav-auth-btn register" onclick="showAuthModal('register')">${t('register')}</button>
        `;
    }
}

// ══════════════════════════════════════════════════════════════════════════════
// PAGE RENDERERS
// ══════════════════════════════════════════════════════════════════════════════

async function renderHomePage(container) {
    container.innerHTML = '<div class="loading-spinner" style="margin: 100px auto;"></div>';
    
    await Promise.all([loadCampaigns(), loadStats(), loadCategories()]);
    
    const hotDeals = state.campaigns.filter(d => d.is_hot);
    const allDeals = state.campaigns;
    
    container.innerHTML = `
        <!-- Hero -->
        <section class="hero">
            <div class="hero-badge">${t('heroBadge')}</div>
            <h1 class="hero-title">
                ${t('heroTitle')} <span class="highlight">${t('heroTitleHighlight')}</span>
            </h1>
            <p class="hero-subtitle">${t('heroSubtitle')}</p>
            <button class="hero-cta" onclick="document.getElementById('deals-section').scrollIntoView({behavior: 'smooth'})">
                ${t('heroCta')} →
            </button>
        </section>
        
        <!-- Stats -->
        <section class="stats-section">
            <div class="stat-card">
                <div class="stat-icon">🎯</div>
                <div class="stat-value" data-count="${state.stats.active_deals}">${state.stats.active_deals}</div>
                <div class="stat-label">${t('activeDeals')}</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">✅</div>
                <div class="stat-value" data-count="${state.stats.completed_deals}">${state.stats.completed_deals}</div>
                <div class="stat-label">${t('completedDeals')}</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">👥</div>
                <div class="stat-value" data-count="${state.stats.total_users}">${state.stats.total_users.toLocaleString()}</div>
                <div class="stat-label">${t('totalUsers')}</div>
            </div>
            <div class="stat-card">
                <div class="stat-icon">💰</div>
                <div class="stat-value" data-count="${state.stats.average_saving}">${state.stats.average_saving}</div>
                <div class="stat-label">${t('avgSaving')}</div>
            </div>
        </section>
        
        <!-- Hot Deals -->
        ${hotDeals.length > 0 ? `
        <section class="hot-deals-section">
            <div class="section-header">
                <h2 class="section-title hot">
                    <span class="icon">🔥</span>
                    ${t('hotDeals')}
                </h2>
                <button class="view-all-btn" onclick="navigate('hot-deals')">
                    ${state.lang === 'ar' ? 'عرض الكل' : 'View All'} →
                </button>
            </div>
            <div class="deals-grid">
                ${hotDeals.slice(0, 4).map(d => renderDealCard(d, true)).join('')}
            </div>
        </section>
        ` : ''}
        
        <!-- Categories -->
        <section>
            <div class="categories-bar" id="categories-bar">
                <button class="category-chip active" data-category="all" onclick="filterDeals('all')">
                    <span class="icon">📦</span> ${t('allCategories')}
                </button>
                ${state.categories.map(cat => `
                    <button class="category-chip" data-category="${cat}" onclick="filterDeals('${cat}')">
                        <span class="icon">${getCategoryIcon(cat)}</span> ${cat}
                    </button>
                `).join('')}
            </div>
        </section>
        
        <!-- All Deals -->
        <section id="deals-section">
            <div class="section-header">
                <h2 class="section-title">
                    <span class="icon">🎁</span>
                    ${state.lang === 'ar' ? 'اكتشف الصفقات' : 'Discover Deals'}
                </h2>
                <select class="sort-select" onchange="sortDeals(this.value)">
                    <option value="default">${t('sortDefault')}</option>
                    <option value="ending">${t('sortEnding')}</option>
                    <option value="discount">${t('sortDiscount')}</option>
                    <option value="popular">${t('sortPopular')}</option>
                </select>
            </div>
            <div class="deals-grid" id="deals-grid">
                ${allDeals.map(d => renderDealCard(d)).join('')}
            </div>
        </section>
        
        <!-- How it works -->
        <section class="how-it-works">
            <h2 class="section-title" style="justify-content: center; margin-bottom: 48px;">
                <span class="icon">💡</span>
                ${t('howItWorks')}
            </h2>
            <div class="steps-container">
                <div class="step-card">
                    <div class="step-number">1</div>
                    <h3 class="step-title">${t('step1Title')}</h3>
                    <p class="step-desc">${t('step1Desc')}</p>
                </div>
                <div class="step-card">
                    <div class="step-number">2</div>
                    <h3 class="step-title">${t('step2Title')}</h3>
                    <p class="step-desc">${t('step2Desc')}</p>
                </div>
                <div class="step-card">
                    <div class="step-number">3</div>
                    <h3 class="step-title">${t('step3Title')}</h3>
                    <p class="step-desc">${t('step3Desc')}</p>
                </div>
                <div class="step-card">
                    <div class="step-number">4</div>
                    <h3 class="step-title">${t('step4Title')}</h3>
                    <p class="step-desc">${t('step4Desc')}</p>
                </div>
            </div>
        </section>
    `;
    
    // Animate stats
    animateCounters();
}

async function renderHotDealsPage(container) {
    container.innerHTML = '<div class="loading-spinner" style="margin: 100px auto;"></div>';
    
    await loadCampaigns({ is_hot: true });
    
    container.innerHTML = `
        <section class="hot-deals-section" style="margin-top: 40px;">
            <div class="section-header">
                <h1 class="section-title hot">
                    <span class="icon">🔥</span>
                    ${t('hotDeals')}
                </h1>
            </div>
            <div class="deals-grid">
                ${state.campaigns.length > 0 
                    ? state.campaigns.map(d => renderDealCard(d, true)).join('')
                    : `<div class="empty-state">
                        <div class="empty-state-icon">🔥</div>
                        <h3>${state.lang === 'ar' ? 'لا توجد صفقات ملتهبة حالياً' : 'No hot deals available'}</h3>
                        <p>${state.lang === 'ar' ? 'تابعنا للحصول على أحدث العروض' : 'Stay tuned for the latest offers'}</p>
                    </div>`
                }
            </div>
        </section>
    `;
}

async function renderCategoriesPage(container) {
    container.innerHTML = '<div class="loading-spinner" style="margin: 100px auto;"></div>';
    
    await Promise.all([loadCampaigns(), loadCategories()]);
    
    container.innerHTML = `
        <section style="padding-top: 40px;">
            <div class="section-header">
                <h1 class="section-title">
                    <span class="icon">📂</span>
                    ${t('categories')}
                </h1>
            </div>
            
            <div class="filter-bar">
                <div class="search-box">
                    <span class="search-icon">🔍</span>
                    <input type="text" placeholder="${state.lang === 'ar' ? 'ابحث عن منتج...' : 'Search products...'}" 
                           oninput="searchDeals(this.value)">
                </div>
                <select class="sort-select" onchange="sortDeals(this.value)">
                    <option value="default">${t('sortDefault')}</option>
                    <option value="ending">${t('sortEnding')}</option>
                    <option value="discount">${t('sortDiscount')}</option>
                    <option value="popular">${t('sortPopular')}</option>
                </select>
            </div>
            
            <div class="categories-bar" id="categories-bar">
                <button class="category-chip active" data-category="all" onclick="filterDeals('all')">
                    <span class="icon">📦</span> ${t('allCategories')}
                </button>
                ${state.categories.map(cat => `
                    <button class="category-chip" data-category="${cat}" onclick="filterDeals('${cat}')">
                        <span class="icon">${getCategoryIcon(cat)}</span> ${cat}
                    </button>
                `).join('')}
            </div>
            
            <div class="deals-grid" id="deals-grid">
                ${state.campaigns.map(d => renderDealCard(d)).join('')}
            </div>
        </section>
    `;
}

async function renderMyDealsPage(container) {
    if (!state.user) {
        container.innerHTML = `
            <div class="empty-state" style="margin-top: 80px;">
                <div class="empty-state-icon">🔐</div>
                <h3>${t('loginRequired')}</h3>
                <p>${t('loginRequiredMsg')}</p>
                <button class="hero-cta" style="margin-top: 24px;" onclick="showAuthModal('login')">
                    ${t('loginNow')}
                </button>
            </div>
        `;
        return;
    }
    
    container.innerHTML = '<div class="loading-spinner" style="margin: 100px auto;"></div>';
    
    const myDeals = await api.get('/api/my-deals');
    
    container.innerHTML = `
        <section style="padding-top: 40px;">
            <div class="my-deals-header">
                <h1 class="section-title">
                    <span class="icon">📦</span>
                    ${t('myDealsTitle')}
                </h1>
                <div class="status-tabs">
                    <button class="status-tab active" data-status="all" onclick="filterMyDeals('all')">${t('all')}</button>
                    <button class="status-tab" data-status="joined" onclick="filterMyDeals('joined')">${t('active')}</button>
                    <button class="status-tab" data-status="processing" onclick="filterMyDeals('processing')">${t('processing')}</button>
                    <button class="status-tab" data-status="completed" onclick="filterMyDeals('completed')">${t('completed')}</button>
                    <button class="status-tab" data-status="refunded" onclick="filterMyDeals('refunded')">${t('refunded')}</button>
                </div>
            </div>
            
            <div id="my-deals-list">
                ${myDeals.length > 0 
                    ? myDeals.map(d => `
                        <div class="my-deal-card" data-status="${d.participant_status}">
                            <div class="my-deal-image">${d.image}</div>
                            <div class="my-deal-info">
                                <h3 class="my-deal-name">${d.name}</h3>
                                <div class="my-deal-price">${formatPrice(d.deal_price)}</div>
                                <span class="my-deal-status ${d.participant_status}">
                                    ${d.participant_status === 'joined' ? '🎯 ' + t('active') : ''}
                                    ${d.participant_status === 'processing' ? '📦 ' + t('processing') : ''}
                                    ${d.participant_status === 'completed' ? '✅ ' + t('completed') : ''}
                                    ${d.participant_status === 'refunded' ? '💰 ' + t('refunded') : ''}
                                </span>
                            </div>
                        </div>
                    `).join('')
                    : `<div class="empty-state">
                        <div class="empty-state-icon">📭</div>
                        <h3>${t('noDeals')}</h3>
                        <p>${t('noDealsMsg')}</p>
                        <button class="hero-cta" style="margin-top: 24px;" onclick="navigate('home')">
                            ${t('heroCta')}
                        </button>
                    </div>`
                }
            </div>
        </section>
    `;
}

async function renderSupportPage(container) {
    const faqs = await api.get('/api/faqs');
    const categories = ['all', 'payments', 'joining', 'refunds', 'delivery', 'account', 'security', 'contact'];
    
    container.innerHTML = `
        <section class="support-hero">
            <h1>${t('supportTitle')}</h1>
            <p>${t('supportSubtitle')}</p>
        </section>
        
        <div class="filter-bar" style="justify-content: center; margin-bottom: 24px;">
            <div class="search-box" style="max-width: 500px;">
                <span class="search-icon">🔍</span>
                <input type="text" placeholder="${t('searchFaq')}" oninput="searchFaqs(this.value)">
            </div>
        </div>
        
        <div class="faq-categories">
            ${categories.map(cat => `
                <button class="faq-category-btn ${cat === 'all' ? 'active' : ''}" 
                        data-category="${cat}"
                        onclick="filterFaqs('${cat}')">
                    ${t('faqCategories.' + cat)}
                </button>
            `).join('')}
        </div>
        
        <div class="faq-list" id="faq-list">
            ${faqs.map(faq => `
                <div class="faq-item" data-category="${faq.category}">
                    <button class="faq-question" onclick="toggleFaq(this)">
                        <span>${state.lang === 'ar' ? faq.q_ar : faq.q_en}</span>
                        <span class="icon">▼</span>
                    </button>
                    <div class="faq-answer">
                        <div class="faq-answer-inner">
                            ${state.lang === 'ar' ? faq.a_ar : faq.a_en}
                        </div>
                    </div>
                </div>
            `).join('')}
        </div>
        
        <div class="ticket-section">
            <h2>${t('createTicket')}</h2>
            <form id="ticket-form" onsubmit="submitTicket(event)">
                <div class="form-group">
                    <label>${t('ticketSubject')}</label>
                    <input type="text" name="subject" required>
                </div>
                <div class="form-group">
                    <label>${t('ticketCategory')}</label>
                    <select name="category" class="sort-select" style="width: 100%;" required>
                        ${categories.filter(c => c !== 'all').map(cat => `
                            <option value="${cat}">${t('faqCategories.' + cat)}</option>
                        `).join('')}
                    </select>
                </div>
                <div class="form-group">
                    <label>${t('ticketMessage')}</label>
                    <textarea name="message" rows="5" style="width: 100%; padding: 14px; background: rgba(14, 23, 51, 0.8); border: 1px solid var(--card-border); border-radius: 10px; color: var(--text-primary); font-size: 15px; resize: vertical;" required></textarea>
                </div>
                <button type="submit" class="auth-submit">${t('sendTicket')}</button>
            </form>
        </div>
    `;
}

function renderAboutPage(container) {
    const storyAr = `
        <p>بدأت قصة صفقة في عام 2023، عندما لاحظنا أن المستهلك الليبي يعاني من ارتفاع أسعار المنتجات وصعوبة الحصول على عروض حقيقية.</p>
        <p>سألنا أنفسنا: ماذا لو جمعنا المشترين معاً للحصول على أسعار الجملة؟ هكذا ولدت فكرة صفقة - منصة الشراء الجماعي التي تمنحك قوة المجموعة.</p>
        <p>اليوم، نفخر بخدمة آلاف العملاء في جميع أنحاء ليبيا، ونسعى دائماً لتقديم أفضل الصفقات مع ضمان الجودة والشفافية.</p>
        <p>رؤيتنا أن نصبح المنصة الأولى للشراء الجماعي في ليبيا والمنطقة، ونعمل على توسيع خدماتنا لتشمل فئات جديدة من المنتجات.</p>
    `;
    
    const storyEn = `
        <p>SAFQA's story began in 2023, when we noticed that Libyan consumers were struggling with high product prices and difficulty finding real offers.</p>
        <p>We asked ourselves: What if we brought buyers together to get wholesale prices? This is how SAFQA was born - a group buying platform that gives you the power of the group.</p>
        <p>Today, we are proud to serve thousands of customers across Libya, and we always strive to provide the best deals while ensuring quality and transparency.</p>
        <p>Our vision is to become the leading group buying platform in Libya and the region, and we are working to expand our services to include new product categories.</p>
    `;
    
    container.innerHTML = `
        <section class="about-hero">
            <h1>${t('aboutTitle')}</h1>
            <p>${t('aboutSubtitle')}</p>
        </section>
        
        <section class="about-section">
            <h2>${state.lang === 'ar' ? 'قصتنا' : 'Our Story'}</h2>
            ${state.lang === 'ar' ? storyAr : storyEn}
        </section>
        
        <section class="about-section">
            <h2>${state.lang === 'ar' ? 'قيمنا' : 'Our Values'}</h2>
            <div class="values-grid">
                <div class="value-card">
                    <div class="value-icon">🤝</div>
                    <h3 class="value-title">${state.lang === 'ar' ? 'الشفافية' : 'Transparency'}</h3>
                    <p class="value-desc">${state.lang === 'ar' ? 'نؤمن بالصدق والوضوح في كل تعاملاتنا' : 'We believe in honesty and clarity in all our dealings'}</p>
                </div>
                <div class="value-card">
                    <div class="value-icon">💎</div>
                    <h3 class="value-title">${state.lang === 'ar' ? 'الجودة' : 'Quality'}</h3>
                    <p class="value-desc">${state.lang === 'ar' ? 'نختار فقط المنتجات الأصلية والموثوقة' : 'We select only original and reliable products'}</p>
                </div>
                <div class="value-card">
                    <div class="value-icon">🎯</div>
                    <h3 class="value-title">${state.lang === 'ar' ? 'التميز' : 'Excellence'}</h3>
                    <p class="value-desc">${state.lang === 'ar' ? 'نسعى لتقديم أفضل تجربة لعملائنا' : 'We strive to provide the best experience for our customers'}</p>
                </div>
                <div class="value-card">
                    <div class="value-icon">🛡️</div>
                    <h3 class="value-title">${state.lang === 'ar' ? 'الأمان' : 'Security'}</h3>
                    <p class="value-desc">${state.lang === 'ar' ? 'حماية بياناتك وأموالك أولويتنا' : 'Protecting your data and money is our priority'}</p>
                </div>
            </div>
        </section>
    `;
}

// ══════════════════════════════════════════════════════════════════════════════
// FILTERING & SORTING
// ══════════════════════════════════════════════════════════════════════════════

async function filterDeals(category) {
    // Update chips
    document.querySelectorAll('.category-chip').forEach(chip => {
        chip.classList.toggle('active', chip.dataset.category === category);
    });
    
    // Load and render
    await loadCampaigns({ category });
    const grid = document.getElementById('deals-grid');
    if (grid) {
        grid.innerHTML = state.campaigns.map(d => renderDealCard(d)).join('');
    }
}

async function sortDeals(sort) {
    const category = document.querySelector('.category-chip.active')?.dataset.category || 'all';
    await loadCampaigns({ category, sort });
    const grid = document.getElementById('deals-grid');
    if (grid) {
        grid.innerHTML = state.campaigns.map(d => renderDealCard(d)).join('');
    }
}

function searchDeals(query) {
    const grid = document.getElementById('deals-grid');
    if (!grid) return;
    
    const cards = grid.querySelectorAll('.deal-card');
    cards.forEach(card => {
        const name = card.querySelector('.deal-name')?.textContent.toLowerCase() || '';
        const category = card.querySelector('.deal-category')?.textContent.toLowerCase() || '';
        const match = name.includes(query.toLowerCase()) || category.includes(query.toLowerCase());
        card.style.display = match ? '' : 'none';
    });
}

function filterMyDeals(status) {
    document.querySelectorAll('.status-tab').forEach(tab => {
        tab.classList.toggle('active', tab.dataset.status === status);
    });
    
    const list = document.getElementById('my-deals-list');
    if (!list) return;
    
    list.querySelectorAll('.my-deal-card').forEach(card => {
        if (status === 'all') {
            card.style.display = '';
        } else {
            card.style.display = card.dataset.status === status ? '' : 'none';
        }
    });
}

function filterFaqs(category) {
    document.querySelectorAll('.faq-category-btn').forEach(btn => {
        btn.classList.toggle('active', btn.dataset.category === category);
    });
    
    document.querySelectorAll('.faq-item').forEach(item => {
        if (category === 'all') {
            item.style.display = '';
        } else {
            item.style.display = item.dataset.category === category ? '' : 'none';
        }
    });
}

function searchFaqs(query) {
    document.querySelectorAll('.faq-item').forEach(item => {
        const question = item.querySelector('.faq-question span')?.textContent.toLowerCase() || '';
        const answer = item.querySelector('.faq-answer-inner')?.textContent.toLowerCase() || '';
        const match = question.includes(query.toLowerCase()) || answer.includes(query.toLowerCase());
        item.style.display = match ? '' : 'none';
    });
}

function toggleFaq(btn) {
    const item = btn.closest('.faq-item');
    const wasOpen = item.classList.contains('open');
    
    // Close all
    document.querySelectorAll('.faq-item').forEach(i => i.classList.remove('open'));
    
    // Toggle clicked
    if (!wasOpen) {
        item.classList.add('open');
    }
}

async function submitTicket(e) {
    e.preventDefault();
    
    if (!state.user) {
        showLoginPrompt();
        return;
    }
    
    const form = e.target;
    const data = {
        subject: form.subject.value,
        category: form.category.value,
        message: form.message.value
    };
    
    const { ok, data: result } = await api.post('/api/support/ticket', data);
    
    if (ok && result.success) {
        showToast(result.message, 'success');
        form.reset();
    } else {
        showToast(result.error || 'حدث خطأ', 'error');
    }
}

// ══════════════════════════════════════════════════════════════════════════════
// ANIMATIONS
// ══════════════════════════════════════════════════════════════════════════════

function animateCounters() {
    document.querySelectorAll('.stat-value[data-count]').forEach(el => {
        const target = parseInt(el.dataset.count);
        const duration = 2000;
        const step = target / (duration / 16);
        let current = 0;
        
        const timer = setInterval(() => {
            current += step;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            el.textContent = Math.floor(current).toLocaleString();
        }, 16);
    });
}

// ══════════════════════════════════════════════════════════════════════════════
// CHAT WIDGET
// ══════════════════════════════════════════════════════════════════════════════

function toggleChat() {
    const widget = document.querySelector('.chat-widget');
    if (widget) {
        widget.classList.toggle('open');
    }
}

// ══════════════════════════════════════════════════════════════════════════════
// INITIALIZATION
// ══════════════════════════════════════════════════════════════════════════════

document.addEventListener('DOMContentLoaded', async () => {
    // Set language direction
    document.body.dir = state.lang === 'ar' ? 'rtl' : 'ltr';
    
    // Check authentication
    await checkAuth();
    
    // Initialize intro
    initIntro();
    
    // Parse initial URL
    const path = window.location.pathname.slice(1) || 'home';
    state.currentPage = path;
    
    // Render page
    renderCurrentPage();
    
    // Handle browser back/forward
    window.addEventListener('popstate', (e) => {
        state.currentPage = e.state?.page || 'home';
        renderCurrentPage();
    });
    
    // Navbar scroll effect
    window.addEventListener('scroll', () => {
        const navbar = document.querySelector('.navbar');
        if (navbar) {
            navbar.classList.toggle('scrolled', window.scrollY > 50);
        }
    });
    
    // Language toggle listeners
    document.querySelectorAll('.lang-btn').forEach(btn => {
        btn.addEventListener('click', () => setLanguage(btn.dataset.lang));
    });
    
    // Auth form listeners
    const registerForm = document.getElementById('register-form');
    const loginForm = document.getElementById('login-form');
    if (registerForm) registerForm.addEventListener('submit', handleRegister);
    if (loginForm) loginForm.addEventListener('submit', handleLogin);
    
    // Auth tab listeners
    document.querySelectorAll('.auth-tab').forEach(tab => {
        tab.addEventListener('click', () => {
            const tabName = tab.dataset.tab;
            document.querySelectorAll('.auth-tab').forEach(t => t.classList.toggle('active', t.dataset.tab === tabName));
            document.querySelectorAll('.auth-form').forEach(f => f.classList.toggle('active', f.id === `${tabName}-form`));
        });
    });
    
    // Modal close on overlay click
    document.querySelectorAll('.modal-overlay').forEach(modal => {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                modal.classList.remove('show');
                document.body.style.overflow = '';
            }
        });
    });
    
    // Login prompt close
    const loginPromptClose = document.querySelector('.login-prompt-close');
    if (loginPromptClose) {
        loginPromptClose.addEventListener('click', hideLoginPrompt);
    }
    
    // Login prompt button
    const loginPromptBtn = document.querySelector('.login-prompt-btn');
    if (loginPromptBtn) {
        loginPromptBtn.addEventListener('click', () => {
            hideLoginPrompt();
            showAuthModal('login');
        });
    }
});

// Make functions global for onclick handlers
window.navigate = navigate;
window.showAuthModal = showAuthModal;
window.hideAuthModal = hideAuthModal;
window.handleLogout = handleLogout;
window.showDealModal = showDealModal;
window.hideDealModal = hideDealModal;
window.joinDeal = joinDeal;
window.hideSuccessOverlay = hideSuccessOverlay;
window.filterDeals = filterDeals;
window.sortDeals = sortDeals;
window.searchDeals = searchDeals;
window.filterMyDeals = filterMyDeals;
window.filterFaqs = filterFaqs;
window.searchFaqs = searchFaqs;
window.toggleFaq = toggleFaq;
window.submitTicket = submitTicket;
window.toggleChat = toggleChat;
window.setLanguage = setLanguage;
window.skipIntro = skipIntro;
window.showLoginPrompt = showLoginPrompt;
window.hideLoginPrompt = hideLoginPrompt;
