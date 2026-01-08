/**
 * ╔══════════════════════════════════════════════════════════════════════════════════════╗
 * ║   صفقة SAFQA - PREMIUM JAVASCRIPT ENGINE                                             ║
 * ╚══════════════════════════════════════════════════════════════════════════════════════╝
 */

// STATE
const state = {
    user: null,
    lang: localStorage.getItem('safqa_lang') || 'ar',
    currentPage: 'home',
    campaigns: [],
    categories: [],
    stats: null,
    filters: { category: 'all', search: '', sort: 'default' },
    introSeen: localStorage.getItem('safqa_intro_seen') === 'true'
};

// TRANSLATIONS
const translations = {
    ar: {
        home: 'الرئيسية', hotDeals: 'صفقات ملتهبة', categories: 'التصنيفات', myDeals: 'صفقاتي', 
        support: 'الدعم', about: 'من نحن', login: 'دخول', register: 'إنشاء حساب', logout: 'خروج',
        heroTitle: 'أهلاً بك في', heroHighlight: 'صفقة',
        heroSubtitle: 'وفّر أكثر مع الشراء الجماعي! انضم لآلاف المشتركين واحصل على أفضل الأسعار.',
        exploreDeals: 'استكشف الصفقات', activeDeals: 'صفقة نشطة', completedDeals: 'صفقة مكتملة',
        happyUsers: 'مستخدم سعيد', avgSavings: 'متوسط التوفير', hotDealsTitle: '🔥 صفقات ملتهبة',
        discoverDeals: 'اكتشف الصفقات', searchPlaceholder: 'ابحث عن منتج...',
        sortDefault: 'الافتراضي', sortEnding: 'الأقرب للانتهاء', sortDiscount: 'الأعلى خصماً', sortPopular: 'الأكثر انضماماً',
        joinNow: 'انضم الآن', joined: 'مشترك', target: 'الهدف', remaining: 'متبقي',
        days: 'يوم', hours: 'ساعة', minutes: 'دقيقة', seconds: 'ثانية', dinarLibyan: 'د.ل',
        howItWorks: 'كيف تعمل صفقة؟',
        step1Title: 'اختر صفقتك', step1Text: 'تصفح الصفقات واختر المنتج المناسب',
        step2Title: 'انضم للمجموعة', step2Text: 'سجل في الصفقة للحصول على السعر الجماعي',
        step3Title: 'انتظر الاكتمال', step3Text: 'عندما يكتمل العدد تُفعّل الصفقة',
        step4Title: 'استلم منتجك', step4Text: 'نوصل لك المنتج بأمان وسرعة',
        paymentMethod: 'طريقة الدفع', sadad: 'سداد', card: 'بطاقة', cash: 'عند الاستلام',
        firstName: 'الاسم الأول', lastName: 'اسم العائلة', email: 'البريد الإلكتروني',
        phone: 'رقم الهاتف', password: 'كلمة المرور', loginTitle: 'تسجيل الدخول', registerTitle: 'إنشاء حساب',
        alreadyJoined: 'أنت مشترك بالفعل', successTitle: 'تم التسجيل بنجاح! 🎉',
        successMessage: 'أنت الآن جزء من هذه الصفقة الرائعة', exploreMore: 'استكشف باقي الصفقات',
        loginRequired: 'سجل دخولك أولاً', loginRequiredText: 'للانضمام للصفقات يرجى تسجيل الدخول',
        all: 'الكل', myDealsTitle: 'صفقاتي', statusAll: 'الكل', statusJoined: 'مشترك',
        statusProcessing: 'قيد التنفيذ', statusCompleted: 'مكتمل', statusRefunded: 'مسترجع',
        noDealsYet: 'لا توجد صفقات بعد', noDealsText: 'لم تنضم لأي صفقة حتى الآن',
        supportTitle: 'مركز الدعم', supportSubtitle: 'كيف يمكننا مساعدتك؟',
        searchFaq: 'ابحث في الأسئلة...', submitTicket: 'إرسال طلب دعم',
        ticketSubject: 'الموضوع', ticketCategory: 'التصنيف', ticketMessage: 'الرسالة', send: 'إرسال',
        aboutTitle: 'من نحن', aboutSubtitle: 'قصة صفقة: من فكرة إلى منصة رائدة',
        ourStory: 'قصتنا', ourValues: 'قيمنا',
        transparency: 'الشفافية', transparencyText: 'نؤمن بالوضوح في كل شيء',
        quality: 'الجودة', qualityText: 'جميع منتجاتنا أصلية 100%',
        excellence: 'التميز', excellenceText: 'نسعى لتقديم أفضل تجربة شراء',
        security: 'الأمان', securityText: 'حماية بياناتك أولويتنا',
        motiv1: '🔥 هانت.. خلاص قربنا من العدد!', motiv2: '🚀 باقي شوية ونفعل الصفقة!',
        motiv3: '💥 زيد خوتك.. كل ما زاد العدد السعر يطيح!', motiv4: '⭐ أنت على وشك توفير مبلغ كبير!',
        motiv5: '🎯 فاضل شوية ونحقق الهدف!', skip: 'تخطي'
    },
    en: {
        home: 'Home', hotDeals: 'Hot Deals', categories: 'Categories', myDeals: 'My Deals',
        support: 'Support', about: 'About', login: 'Login', register: 'Sign Up', logout: 'Logout',
        heroTitle: 'Welcome to', heroHighlight: 'SAFQA',
        heroSubtitle: 'Save more with group buying! Join thousands and get the best prices.',
        exploreDeals: 'Explore Deals', activeDeals: 'Active Deals', completedDeals: 'Completed Deals',
        happyUsers: 'Happy Users', avgSavings: 'Avg Savings', hotDealsTitle: '🔥 Hot Deals',
        discoverDeals: 'Discover Deals', searchPlaceholder: 'Search products...',
        sortDefault: 'Default', sortEnding: 'Ending Soon', sortDiscount: 'Highest Discount', sortPopular: 'Most Popular',
        joinNow: 'Join Now', joined: 'Joined', target: 'Target', remaining: 'Remaining',
        days: 'Days', hours: 'Hours', minutes: 'Minutes', seconds: 'Seconds', dinarLibyan: 'LYD',
        howItWorks: 'How SAFQA Works',
        step1Title: 'Choose Deal', step1Text: 'Browse and select your product',
        step2Title: 'Join Group', step2Text: 'Sign up for group pricing',
        step3Title: 'Wait', step3Text: 'Deal activates when target reached',
        step4Title: 'Receive', step4Text: 'Fast delivery to your door',
        paymentMethod: 'Payment Method', sadad: 'SADAD', card: 'Card', cash: 'Cash on Delivery',
        firstName: 'First Name', lastName: 'Last Name', email: 'Email',
        phone: 'Phone', password: 'Password', loginTitle: 'Login', registerTitle: 'Create Account',
        alreadyJoined: 'Already Joined', successTitle: 'Successfully Joined! 🎉',
        successMessage: 'You are now part of this amazing deal', exploreMore: 'Explore More',
        loginRequired: 'Login Required', loginRequiredText: 'Please login to join deals',
        all: 'All', myDealsTitle: 'My Deals', statusAll: 'All', statusJoined: 'Joined',
        statusProcessing: 'Processing', statusCompleted: 'Completed', statusRefunded: 'Refunded',
        noDealsYet: 'No Deals Yet', noDealsText: "You haven't joined any deals",
        supportTitle: 'Support Center', supportSubtitle: 'How can we help?',
        searchFaq: 'Search FAQs...', submitTicket: 'Submit Request',
        ticketSubject: 'Subject', ticketCategory: 'Category', ticketMessage: 'Message', send: 'Send',
        aboutTitle: 'About Us', aboutSubtitle: "SAFQA's Story",
        ourStory: 'Our Story', ourValues: 'Our Values',
        transparency: 'Transparency', transparencyText: 'We believe in clarity',
        quality: 'Quality', qualityText: 'All products 100% original',
        excellence: 'Excellence', excellenceText: 'Best shopping experience',
        security: 'Security', securityText: 'Your data protection is priority',
        motiv1: '🔥 Almost there!', motiv2: '🚀 Just a bit more!',
        motiv3: '💥 More people = lower price!', motiv4: '⭐ About to save big!',
        motiv5: '🎯 Almost at goal!', skip: 'Skip'
    }
};

const t = (key) => translations[state.lang][key] || key;

// API
const api = {
    async get(url) { return (await fetch(url)).json(); },
    async post(url, data) { return (await fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })).json(); }
};

// UTILITIES
const formatPrice = (price) => `${price.toLocaleString()} ${t('dinarLibyan')}`;
const formatTime = (seconds) => {
    if (seconds <= 0) return { d: 0, h: 0, m: 0, s: 0 };
    return { d: Math.floor(seconds / 86400), h: Math.floor((seconds % 86400) / 3600), m: Math.floor((seconds % 3600) / 60), s: seconds % 60 };
};
const getMotivationalMessage = (progress) => {
    if (progress < 20) return t('motiv1');
    if (progress < 40) return t('motiv2');
    if (progress < 60) return t('motiv3');
    if (progress < 80) return t('motiv4');
    return t('motiv5');
};
const getCategoryIcon = (cat) => ({ 'إلكترونيات': '💻', 'هواتف ذكية': '📱', 'ألعاب وترفيه': '🎮', 'أجهزة منزلية': '🏠', 'عناية وجمال': '✨', 'رياضة ولياقة': '💪', 'إكسسوارات السيارات': '🚗' }[cat] || '📦');
const generateDeviceToken = () => { let t = localStorage.getItem('safqa_device'); if (!t) { t = 'dev_' + Math.random().toString(36).substr(2, 16); localStorage.setItem('safqa_device', t); } return t; };

// TOAST
const showToast = (message, type = 'success') => {
    const container = document.getElementById('toast-container');
    const toast = document.createElement('div');
    toast.className = `toast toast--${type}`;
    toast.innerHTML = `<span class="toast__icon">${type === 'success' ? '✓' : '✕'}</span><span class="toast__message">${message}</span>`;
    container.appendChild(toast);
    setTimeout(() => toast.remove(), 4000);
};

// INTRO
const initIntro = () => {
    const intro = document.getElementById('intro-screen');
    if (!intro || state.introSeen) { intro?.classList.add('hidden'); return; }
    const lines = intro.querySelectorAll('.intro-text-line');
    lines.forEach((line, i) => setTimeout(() => line.classList.add('visible'), 300 + (i * 900)));
    const autoSkip = setTimeout(() => exitIntro(), 8000);
    intro.querySelector('.intro-skip')?.addEventListener('click', () => { clearTimeout(autoSkip); exitIntro(); });
};
const exitIntro = () => {
    const intro = document.getElementById('intro-screen');
    intro?.classList.add('exiting');
    localStorage.setItem('safqa_intro_seen', 'true');
    state.introSeen = true;
    setTimeout(() => intro?.classList.add('hidden'), 1000);
};

// MOUSE GLOW
const initMouseGlow = () => {
    const glow = document.querySelector('.mouse-glow');
    if (!glow) return;
    let timeout;
    document.addEventListener('mousemove', (e) => {
        glow.classList.add('active');
        glow.style.left = e.clientX + 'px';
        glow.style.top = e.clientY + 'px';
        clearTimeout(timeout);
        timeout = setTimeout(() => glow.classList.remove('active'), 2000);
    });
};

// NAVBAR
const initNavbar = () => {
    window.addEventListener('scroll', () => document.getElementById('navbar')?.classList.toggle('scrolled', window.scrollY > 50));
};
const updateNavAuth = () => {
    const authContainer = document.getElementById('nav-auth');
    if (!authContainer) return;
    if (state.user) {
        authContainer.innerHTML = `<div class="user-menu"><div class="user-trigger"><div class="user-avatar">${state.user.first_name[0]}</div><span class="user-name">${state.user.first_name}</span></div><div class="user-dropdown"><a href="#" class="dropdown-item" onclick="event.preventDefault(); navigate('my-deals')">📦 ${t('myDeals')}</a><a href="#" class="dropdown-item dropdown-item--danger" onclick="event.preventDefault(); logout()">🚪 ${t('logout')}</a></div></div>`;
    } else {
        authContainer.innerHTML = `<button class="btn btn--ghost" onclick="showAuthModal('login')">${t('login')}</button><button class="btn btn--primary" onclick="showAuthModal('register')">${t('register')}</button>`;
    }
};

// LANGUAGE
const setLanguage = (lang) => {
    state.lang = lang;
    localStorage.setItem('safqa_lang', lang);
    document.body.dir = lang === 'ar' ? 'rtl' : 'ltr';
    document.documentElement.lang = lang;
    document.querySelectorAll('.lang-btn').forEach(btn => btn.classList.toggle('active', btn.dataset.lang === lang));
    renderPage();
    updateNavAuth();
};
const initLangToggle = () => {
    document.querySelectorAll('.lang-btn').forEach(btn => btn.addEventListener('click', () => setLanguage(btn.dataset.lang)));
    document.body.dir = state.lang === 'ar' ? 'rtl' : 'ltr';
};

// AUTH
const checkAuth = async () => {
    try { const data = await api.get('/api/auth/me'); if (data.authenticated) state.user = data.user; } catch (e) {}
    updateNavAuth();
};
const showAuthModal = (tab = 'login') => {
    document.getElementById('auth-modal').classList.add('show');
    document.querySelectorAll('.auth-tab').forEach(t => t.classList.toggle('active', t.dataset.tab === tab));
    document.querySelectorAll('.auth-form').forEach(f => f.classList.toggle('active', f.id === `${tab}-form`));
};
const hideAuthModal = () => document.getElementById('auth-modal').classList.remove('show');
const initAuthForms = () => {
    document.querySelectorAll('.auth-tab').forEach(tab => {
        tab.addEventListener('click', () => {
            const tabName = tab.dataset.tab;
            document.querySelectorAll('.auth-tab').forEach(t => t.classList.toggle('active', t === tab));
            document.querySelectorAll('.auth-form').forEach(f => f.classList.toggle('active', f.id === `${tabName}-form`));
        });
    });
    document.getElementById('login-form')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const form = e.target;
        const res = await api.post('/api/auth/login', { email: form.email.value, password: form.password.value });
        if (res.success) { state.user = res.user; hideAuthModal(); updateNavAuth(); showToast(res.message[state.lang]); form.reset(); }
        else showToast(res.error[state.lang], 'error');
    });
    document.getElementById('register-form')?.addEventListener('submit', async (e) => {
        e.preventDefault();
        const form = e.target;
        form.querySelectorAll('.form-error').forEach(el => el.remove());
        form.querySelectorAll('input').forEach(el => el.classList.remove('error'));
        const res = await api.post('/api/auth/register', { first_name: form.first_name.value, last_name: form.last_name.value, email: form.email.value, phone: form.phone.value, password: form.password.value });
        if (res.success) { state.user = res.user; hideAuthModal(); updateNavAuth(); showToast(res.message[state.lang]); form.reset(); }
        else res.errors?.forEach(err => { const input = form.querySelector(`[name="${err.field}"]`); if (input) { input.classList.add('error'); const errorEl = document.createElement('div'); errorEl.className = 'form-error'; errorEl.textContent = err[state.lang]; input.parentNode.appendChild(errorEl); }});
    });
};
const logout = async () => { await api.post('/api/auth/logout', {}); state.user = null; updateNavAuth(); navigate('home'); showToast(state.lang === 'ar' ? 'تم تسجيل الخروج' : 'Logged out'); };

// DATA
const loadData = async () => {
    try {
        const [campaigns, categories, stats] = await Promise.all([api.get('/api/campaigns'), api.get('/api/categories'), api.get('/api/stats')]);
        state.campaigns = campaigns; state.categories = categories; state.stats = stats;
    } catch (e) { console.error('Failed to load data:', e); }
};

// RENDER DEAL CARD
const renderDealCard = (deal, isHot = false) => {
    const time = formatTime(deal.time_remaining);
    const isUrgent = deal.time_remaining < 3600 * 6;
    return `<div class="deal-card ${isHot || deal.is_hot ? 'deal-card--hot' : ''}" onclick="showDealModal(${deal.id})">
        <div class="deal-card__image">${deal.image}<div class="deal-card__badges">${deal.is_hot ? '<span class="badge badge--hot">🔥 HOT</span>' : ''}<span class="badge badge--discount">-${deal.discount}%</span></div></div>
        <div class="deal-card__content">
            <div class="deal-card__category">${getCategoryIcon(deal.category)} ${deal.category}</div>
            <h3 class="deal-card__name">${deal.name}</h3>
            <div class="deal-card__prices"><span class="deal-card__price">${formatPrice(deal.deal_price)}</span><span class="deal-card__original">${formatPrice(deal.original_price)}</span></div>
            <div class="progress"><div class="progress__bar"><div class="progress__fill" style="width: ${deal.progress}%"></div></div><div class="progress__stats"><span>${deal.current} ${t('joined')}</span><span>${t('target')}: ${deal.target}</span></div></div>
            <div class="deal-card__countdown ${isUrgent ? 'deal-card__countdown--urgent' : ''}">⏱️ ${t('remaining')}: ${time.d}${t('days').charAt(0)} ${time.h}${t('hours').charAt(0)} ${time.m}${t('minutes').charAt(0)}</div>
        </div></div>`;
};

// PAGES
const renderHomePage = () => {
    const main = document.getElementById('main-content');
    const hotDeals = state.campaigns.filter(c => c.is_hot).slice(0, 6);
    const allDeals = state.campaigns.slice(0, 12);
    main.innerHTML = `
        <section class="hero">
            <div class="hero-badge"><span>✨</span> ${state.lang === 'ar' ? 'منصة الشراء الجماعي الأولى في ليبيا' : "Libya's #1 Group Buying Platform"}</div>
            <h1 class="hero-title">${t('heroTitle')} <span class="highlight">${t('heroHighlight')}</span></h1>
            <p class="hero-subtitle">${t('heroSubtitle')}</p>
            <button class="btn btn--primary btn--lg" onclick="navigate('categories')">${t('exploreDeals')} ←</button>
        </section>
        <section class="stats-grid">
            <div class="stat-card"><div class="stat-icon">🎯</div><div class="stat-value" data-count="${state.stats?.active_deals || 28}">0</div><div class="stat-label">${t('activeDeals')}</div></div>
            <div class="stat-card"><div class="stat-icon">✅</div><div class="stat-value" data-count="${state.stats?.completed_deals || 156}">0</div><div class="stat-label">${t('completedDeals')}</div></div>
            <div class="stat-card"><div class="stat-icon">👥</div><div class="stat-value" data-count="${state.stats?.total_users || 3847}">0</div><div class="stat-label">${t('happyUsers')}</div></div>
            <div class="stat-card"><div class="stat-icon">💰</div><div class="stat-value" data-count="${state.stats?.average_saving || 32}">0</div><div class="stat-label">${t('avgSavings')}%</div></div>
        </section>
        <section class="section"><div class="hot-deals-wrapper"><div class="section-header"><h2 class="section-title section-title--gold"><span class="section-title__icon">🔥</span>${t('hotDealsTitle')}</h2><a href="#" class="btn btn--ghost" onclick="event.preventDefault(); navigate('hot-deals')">${state.lang === 'ar' ? 'عرض الكل' : 'View All'} →</a></div><div class="deals-grid">${hotDeals.map(d => renderDealCard(d, true)).join('')}</div></div></section>
        <section class="section"><div class="section-header"><h2 class="section-title"><span class="section-title__icon">📦</span>${t('discoverDeals')}</h2></div>
            <div class="categories-bar"><button class="category-chip active" onclick="filterDeals('all')"><span class="category-chip__icon">🌟</span>${t('all')}</button>${state.categories.map(cat => `<button class="category-chip" onclick="filterDeals('${cat}')"><span class="category-chip__icon">${getCategoryIcon(cat)}</span>${cat}</button>`).join('')}</div>
            <div class="deals-grid" id="deals-container">${allDeals.map(d => renderDealCard(d)).join('')}</div>
        </section>
        <section class="section"><h2 class="section-title" style="justify-content: center;"><span class="section-title__icon">💡</span>${t('howItWorks')}</h2>
            <div class="steps-grid">
                <div class="step-card"><div class="step-number">1</div><h3 class="step-title">${t('step1Title')}</h3><p class="step-text">${t('step1Text')}</p></div>
                <div class="step-card"><div class="step-number">2</div><h3 class="step-title">${t('step2Title')}</h3><p class="step-text">${t('step2Text')}</p></div>
                <div class="step-card"><div class="step-number">3</div><h3 class="step-title">${t('step3Title')}</h3><p class="step-text">${t('step3Text')}</p></div>
                <div class="step-card"><div class="step-number">4</div><h3 class="step-title">${t('step4Title')}</h3><p class="step-text">${t('step4Text')}</p></div>
            </div>
        </section>`;
    animateCounters();
};

const renderHotDealsPage = () => {
    const main = document.getElementById('main-content');
    const hotDeals = state.campaigns.filter(c => c.is_hot);
    main.innerHTML = `<section class="section"><div class="section-header"><h1 class="section-title section-title--gold"><span class="section-title__icon">🔥</span>${t('hotDealsTitle')}</h1></div><div class="hot-deals-wrapper"><div class="deals-grid">${hotDeals.map(d => renderDealCard(d, true)).join('')}</div></div></section>`;
};

const renderFilteredDeals = () => {
    let deals = [...state.campaigns];
    if (state.filters.category !== 'all') deals = deals.filter(d => d.category === state.filters.category);
    if (state.filters.search) { const s = state.filters.search.toLowerCase(); deals = deals.filter(d => d.name.toLowerCase().includes(s) || d.category.toLowerCase().includes(s)); }
    switch (state.filters.sort) { case 'ending': deals.sort((a, b) => a.time_remaining - b.time_remaining); break; case 'discount': deals.sort((a, b) => b.discount - a.discount); break; case 'popular': deals.sort((a, b) => b.current - a.current); break; }
    return deals.length === 0 ? `<div class="empty-state" style="grid-column:1/-1;"><div class="empty-state__icon">🔍</div><h3 class="empty-state__title">${state.lang === 'ar' ? 'لا توجد نتائج' : 'No results'}</h3></div>` : deals.map(d => renderDealCard(d)).join('');
};

const renderCategoriesPage = () => {
    const main = document.getElementById('main-content');
    main.innerHTML = `<section class="section"><div class="section-header"><h1 class="section-title"><span class="section-title__icon">📦</span>${t('categories')}</h1></div>
        <div class="filter-bar"><div class="search-input"><span class="search-input__icon">🔍</span><input type="text" placeholder="${t('searchPlaceholder')}" oninput="searchDeals(this.value)"></div><select class="sort-select" onchange="sortDeals(this.value)"><option value="default">${t('sortDefault')}</option><option value="ending">${t('sortEnding')}</option><option value="discount">${t('sortDiscount')}</option><option value="popular">${t('sortPopular')}</option></select></div>
        <div class="categories-bar"><button class="category-chip ${state.filters.category === 'all' ? 'active' : ''}" onclick="filterDeals('all')"><span class="category-chip__icon">🌟</span>${t('all')}</button>${state.categories.map(cat => `<button class="category-chip ${state.filters.category === cat ? 'active' : ''}" onclick="filterDeals('${cat}')"><span class="category-chip__icon">${getCategoryIcon(cat)}</span>${cat}</button>`).join('')}</div>
        <div class="deals-grid" id="deals-container">${renderFilteredDeals()}</div></section>`;
};

const filterDeals = (category) => {
    state.filters.category = category;
    document.querySelectorAll('.category-chip').forEach(chip => chip.classList.toggle('active', (category === 'all' && chip.textContent.includes(t('all'))) || chip.textContent.trim().includes(category)));
    const container = document.getElementById('deals-container'); if (container) container.innerHTML = renderFilteredDeals();
};
const searchDeals = (query) => { state.filters.search = query; const container = document.getElementById('deals-container'); if (container) container.innerHTML = renderFilteredDeals(); };
const sortDeals = (sort) => { state.filters.sort = sort; const container = document.getElementById('deals-container'); if (container) container.innerHTML = renderFilteredDeals(); };

const renderMyDealsPage = async () => {
    const main = document.getElementById('main-content');
    if (!state.user) { main.innerHTML = `<div class="empty-state"><div class="empty-state__icon">🔐</div><h2 class="empty-state__title">${t('loginRequired')}</h2><p class="empty-state__text">${t('loginRequiredText')}</p><button class="btn btn--primary btn--lg" onclick="showAuthModal('login')">${t('login')}</button></div>`; return; }
    const deals = await api.get('/api/my-deals');
    main.innerHTML = `<section class="section"><div class="my-deals-header"><h1 class="section-title"><span class="section-title__icon">📦</span>${t('myDealsTitle')}</h1><div class="status-tabs"><button class="status-tab active" onclick="filterMyDeals('all', this)">${t('statusAll')}</button><button class="status-tab" onclick="filterMyDeals('joined', this)">${t('statusJoined')}</button><button class="status-tab" onclick="filterMyDeals('processing', this)">${t('statusProcessing')}</button><button class="status-tab" onclick="filterMyDeals('completed', this)">${t('statusCompleted')}</button></div></div>
        <div id="my-deals-list">${deals.length === 0 ? `<div class="empty-state"><div class="empty-state__icon">📦</div><h2 class="empty-state__title">${t('noDealsYet')}</h2><p class="empty-state__text">${t('noDealsText')}</p><button class="btn btn--primary btn--lg" onclick="navigate('categories')">${t('exploreDeals')}</button></div>` : deals.map(deal => `<div class="my-deal-card" onclick="showDealModal(${deal.campaign_id})"><div class="my-deal-card__image">${deal.image}</div><div class="my-deal-card__info"><h3 class="my-deal-card__name">${deal.name}</h3><div class="my-deal-card__price">${formatPrice(deal.deal_price)}</div><span class="status-chip status-chip--${deal.participant_status}">${t('status' + deal.participant_status.charAt(0).toUpperCase() + deal.participant_status.slice(1))}</span></div></div>`).join('')}</div></section>`;
};
const filterMyDeals = async (status, btn) => {
    document.querySelectorAll('.status-tab').forEach(t => t.classList.remove('active')); btn.classList.add('active');
    const deals = await api.get(status === 'all' ? '/api/my-deals' : `/api/my-deals?status=${status}`);
    document.getElementById('my-deals-list').innerHTML = deals.length === 0 ? `<div class="empty-state"><div class="empty-state__icon">📭</div><h3 class="empty-state__title">${state.lang === 'ar' ? 'لا توجد صفقات' : 'No deals'}</h3></div>` : deals.map(deal => `<div class="my-deal-card" onclick="showDealModal(${deal.campaign_id})"><div class="my-deal-card__image">${deal.image}</div><div class="my-deal-card__info"><h3 class="my-deal-card__name">${deal.name}</h3><div class="my-deal-card__price">${formatPrice(deal.deal_price)}</div><span class="status-chip status-chip--${deal.participant_status}">${t('status' + deal.participant_status.charAt(0).toUpperCase() + deal.participant_status.slice(1))}</span></div></div>`).join('');
};

const renderSupportPage = async () => {
    const main = document.getElementById('main-content');
    const faqs = await api.get('/api/faqs');
    const faqCategories = [...new Set(faqs.map(f => f.category))];
    main.innerHTML = `<section class="support-hero"><h1 class="support-hero__title">${t('supportTitle')}</h1><p class="support-hero__subtitle">${t('supportSubtitle')}</p></section>
        <section class="section"><div class="filter-bar" style="justify-content:center;margin-bottom:32px;"><div class="search-input" style="max-width:500px;"><span class="search-input__icon">🔍</span><input type="text" placeholder="${t('searchFaq')}" oninput="searchFaqs(this.value)"></div></div>
            <div class="faq-categories"><button class="category-chip active" onclick="filterFaqs('all', this)">${t('all')}</button>${faqCategories.map(cat => `<button class="category-chip" onclick="filterFaqs('${cat}', this)">${cat}</button>`).join('')}</div>
            <div class="faq-list" id="faq-list">${faqs.map(faq => `<div class="faq-item" data-category="${faq.category}"><button class="faq-question" onclick="toggleFaq(this)"><span>${state.lang === 'ar' ? faq.q_ar : faq.q_en}</span><span class="faq-question__icon">▼</span></button><div class="faq-answer"><div class="faq-answer__inner">${state.lang === 'ar' ? faq.a_ar : faq.a_en}</div></div></div>`).join('')}</div>
        </section>
        <section class="ticket-section"><h2 class="ticket-section__title">${t('submitTicket')}</h2><form id="ticket-form"><div class="form-group"><label>${t('ticketSubject')}</label><input type="text" name="subject" required></div><div class="form-group"><label>${t('ticketCategory')}</label><select name="category" required><option value="payments">${state.lang === 'ar' ? 'الدفع' : 'Payments'}</option><option value="joining">${state.lang === 'ar' ? 'الانضمام' : 'Joining'}</option><option value="refunds">${state.lang === 'ar' ? 'الاسترجاع' : 'Refunds'}</option><option value="delivery">${state.lang === 'ar' ? 'التوصيل' : 'Delivery'}</option><option value="other">${state.lang === 'ar' ? 'أخرى' : 'Other'}</option></select></div><div class="form-group"><label>${t('ticketMessage')}</label><textarea name="message" rows="5" required></textarea></div><button type="submit" class="btn btn--primary btn--full">${t('send')}</button></form></section>`;
    document.getElementById('ticket-form')?.addEventListener('submit', async (e) => {
        e.preventDefault(); if (!state.user) { showLoginPrompt(); return; }
        const form = e.target; const res = await api.post('/api/support/ticket', { subject: form.subject.value, category: form.category.value, message: form.message.value });
        if (res.success) { showToast(res.message[state.lang]); form.reset(); } else showToast(res.error?.[state.lang] || 'Error', 'error');
    });
};
const toggleFaq = (btn) => btn.closest('.faq-item').classList.toggle('open');
const filterFaqs = (category, btn) => { document.querySelectorAll('.faq-categories .category-chip').forEach(c => c.classList.remove('active')); btn.classList.add('active'); document.querySelectorAll('.faq-item').forEach(item => item.style.display = (category === 'all' || item.dataset.category === category) ? 'block' : 'none'); };
const searchFaqs = (query) => { const q = query.toLowerCase(); document.querySelectorAll('.faq-item').forEach(item => item.style.display = item.textContent.toLowerCase().includes(q) ? 'block' : 'none'); };

const renderAboutPage = () => {
    const main = document.getElementById('main-content');
    const story = state.lang === 'ar' ? 'بدأت فكرة "صفقة" في 2023 من مجموعة شباب ليبيين آمنوا بقوة التعاون والشراء الجماعي. لاحظنا أن الكثير من الليبيين يرغبون في شراء منتجات عالية الجودة لكن الأسعار المرتفعة تقف حاجزاً. من هنا جاءت فكرة صفقة: ماذا لو جمعنا عدداً كبيراً من المشترين للحصول على سعر الجملة؟ اليوم نفخر بخدمة آلاف العملاء.' : 'SAFQA started in 2023 from a group of young Libyans who believed in group buying power. We noticed many want quality products but high prices are a barrier. That\'s where SAFQA came from: what if we gathered buyers for wholesale prices? Today we proudly serve thousands.';
    main.innerHTML = `<section class="about-hero"><h1 class="about-hero__title">${t('aboutTitle')}</h1><p class="about-hero__subtitle">${t('aboutSubtitle')}</p></section>
        <section class="about-section"><h2 class="about-section__title">${t('ourStory')}</h2><p>${story}</p></section>
        <section class="about-section"><h2 class="about-section__title">${t('ourValues')}</h2>
            <div class="values-grid">
                <div class="value-card"><div class="value-card__icon">🤝</div><h3 class="value-card__title">${t('transparency')}</h3><p class="value-card__text">${t('transparencyText')}</p></div>
                <div class="value-card"><div class="value-card__icon">💎</div><h3 class="value-card__title">${t('quality')}</h3><p class="value-card__text">${t('qualityText')}</p></div>
                <div class="value-card"><div class="value-card__icon">🎯</div><h3 class="value-card__title">${t('excellence')}</h3><p class="value-card__text">${t('excellenceText')}</p></div>
                <div class="value-card"><div class="value-card__icon">🛡️</div><h3 class="value-card__title">${t('security')}</h3><p class="value-card__text">${t('securityText')}</p></div>
            </div>
        </section>`;
};

// DEAL MODAL
let countdownInterval = null;
const showDealModal = async (dealId) => {
    const modal = document.getElementById('deal-modal');
    const content = document.getElementById('deal-modal-content');
    const deal = await api.get(`/api/campaigns/${dealId}`);
    const time = formatTime(deal.time_remaining);
    content.innerHTML = `<button class="modal__close" onclick="hideDealModal()">✕</button>
        <div class="modal__header"><div class="modal__image">${deal.image}</div><div class="modal__info"><div class="modal__category">${getCategoryIcon(deal.category)} ${deal.category}</div><h2 class="modal__name">${deal.name}</h2><div class="modal__prices"><span class="modal__price">${formatPrice(deal.deal_price)}</span><span class="modal__original">${formatPrice(deal.original_price)}</span><span class="modal__discount">-${deal.discount}%</span></div></div></div>
        <div class="modal__body"><p style="color:var(--text-secondary);margin-bottom:28px;line-height:1.8;">${deal.description}</p>
            <div class="progress-section"><div class="progress-header"><span class="progress-current">${deal.current} ${t('joined')}</span><span class="progress-target">${t('target')}: ${deal.target}</span></div><div class="progress__bar progress__bar--large"><div class="progress__fill" style="width:${deal.progress}%"></div></div><div class="motivational">${getMotivationalMessage(deal.progress)}</div></div>
            <div class="countdown" id="modal-countdown" data-remaining="${deal.time_remaining}"><div class="countdown__item"><div class="countdown__value" id="cd-days">${time.d}</div><div class="countdown__label">${t('days')}</div></div><div class="countdown__item"><div class="countdown__value" id="cd-hours">${time.h}</div><div class="countdown__label">${t('hours')}</div></div><div class="countdown__item"><div class="countdown__value" id="cd-minutes">${time.m}</div><div class="countdown__label">${t('minutes')}</div></div><div class="countdown__item"><div class="countdown__value" id="cd-seconds">${time.s}</div><div class="countdown__label">${t('seconds')}</div></div></div>
            <div class="payment-section"><h3 class="payment-section__title">${t('paymentMethod')}</h3><div class="payment-options"><div class="payment-option selected" onclick="selectPayment(this)"><div class="payment-option__icon">🏦</div><div class="payment-option__name">${t('sadad')}</div></div><div class="payment-option" onclick="selectPayment(this)"><div class="payment-option__icon">💳</div><div class="payment-option__name">${t('card')}</div></div><div class="payment-option" onclick="selectPayment(this)"><div class="payment-option__icon">💵</div><div class="payment-option__name">${t('cash')}</div></div></div></div>
            <button class="btn btn--gold btn--lg btn--full" ${deal.user_joined ? 'disabled' : ''} onclick="joinDeal(${deal.id})">${deal.user_joined ? '✓ ' + t('alreadyJoined') : t('joinNow')}</button>
        </div>`;
    modal.classList.add('show');
    startCountdown();
};
const hideDealModal = () => { document.getElementById('deal-modal').classList.remove('show'); if (countdownInterval) { clearInterval(countdownInterval); countdownInterval = null; } };
const startCountdown = () => {
    const countdown = document.getElementById('modal-countdown'); if (!countdown) return;
    let remaining = parseInt(countdown.dataset.remaining);
    countdownInterval = setInterval(() => {
        remaining--; if (remaining <= 0) { clearInterval(countdownInterval); return; }
        const time = formatTime(remaining);
        document.getElementById('cd-days').textContent = time.d; document.getElementById('cd-hours').textContent = time.h;
        document.getElementById('cd-minutes').textContent = time.m; document.getElementById('cd-seconds').textContent = time.s;
    }, 1000);
};
const selectPayment = (el) => { document.querySelectorAll('.payment-option').forEach(p => p.classList.remove('selected')); el.classList.add('selected'); };
const joinDeal = async (dealId) => {
    if (!state.user) { hideDealModal(); showLoginPrompt(); return; }
    const res = await api.post(`/api/campaigns/${dealId}/join`, { device_token: generateDeviceToken() });
    if (res.success) { hideDealModal(); showSuccessOverlay(); await loadData(); }
    else if (res.code === 'AUTH_REQUIRED') { hideDealModal(); showLoginPrompt(); }
    else showToast(res.error?.[state.lang] || 'Error', 'error');
};

// LOGIN PROMPT
const showLoginPrompt = () => document.getElementById('login-prompt').classList.add('show');
const hideLoginPrompt = () => document.getElementById('login-prompt').classList.remove('show');

// SUCCESS OVERLAY + CONFETTI
const showSuccessOverlay = () => { document.getElementById('success-overlay').classList.add('show'); launchConfetti(); };
const hideSuccessOverlay = () => document.getElementById('success-overlay').classList.remove('show');
const launchConfetti = () => {
    const canvas = document.getElementById('confetti-canvas'); const ctx = canvas.getContext('2d');
    canvas.width = window.innerWidth; canvas.height = window.innerHeight;
    const particles = []; const colors = ['#00E5FF', '#18F0C8', '#F5C542', '#7C3AED', '#FF6B6B', '#FFFFFF'];
    for (let i = 0; i < 150; i++) particles.push({ x: canvas.width / 2, y: canvas.height / 2, vx: (Math.random() - 0.5) * 20, vy: (Math.random() - 0.5) * 20 - 10, color: colors[Math.floor(Math.random() * colors.length)], size: Math.random() * 8 + 4, rotation: Math.random() * 360, rotationSpeed: (Math.random() - 0.5) * 10 });
    let frame = 0;
    const animate = () => {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        particles.forEach(p => { p.x += p.vx; p.y += p.vy; p.vy += 0.3; p.rotation += p.rotationSpeed; p.vx *= 0.99; ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.rotation * Math.PI / 180); ctx.fillStyle = p.color; ctx.fillRect(-p.size / 2, -p.size / 2, p.size, p.size); ctx.restore(); });
        frame++; if (frame < 200) requestAnimationFrame(animate); else ctx.clearRect(0, 0, canvas.width, canvas.height);
    };
    animate();
};

// CHAT
const toggleChat = () => document.querySelector('.chat-widget').classList.toggle('open');

// ANIMATED COUNTERS
const animateCounters = () => {
    document.querySelectorAll('[data-count]').forEach(counter => {
        const target = parseInt(counter.dataset.count); const duration = 2000; const start = performance.now();
        const animate = (now) => { const elapsed = now - start; const progress = Math.min(elapsed / duration, 1); const eased = 1 - Math.pow(1 - progress, 4); counter.textContent = Math.floor(target * eased).toLocaleString(); if (progress < 1) requestAnimationFrame(animate); else counter.textContent = target.toLocaleString(); };
        requestAnimationFrame(animate);
    });
};

// NAVIGATION
const navigate = (page) => {
    state.currentPage = page; state.filters = { category: 'all', search: '', sort: 'default' };
    const urls = { 'home': '/', 'hot-deals': '/hot-deals', 'categories': '/categories', 'my-deals': '/my-deals', 'support': '/support', 'about': '/about' };
    history.pushState({}, '', urls[page] || '/');
    document.querySelectorAll('.nav-link').forEach(link => link.classList.toggle('active', link.dataset.page === page));
    window.scrollTo({ top: 0, behavior: 'smooth' });
    renderPage();
};

const renderPage = () => {
    const main = document.getElementById('main-content');
    main.innerHTML = '<div style="text-align:center;padding:100px;"><div class="spinner"></div></div>';
    switch (state.currentPage) {
        case 'home': renderHomePage(); break;
        case 'hot-deals': renderHotDealsPage(); break;
        case 'categories': renderCategoriesPage(); break;
        case 'my-deals': renderMyDealsPage(); break;
        case 'support': renderSupportPage(); break;
        case 'about': renderAboutPage(); break;
        default: renderHomePage();
    }
};

// INIT
const init = async () => {
    const path = window.location.pathname;
    if (path.includes('hot-deals')) state.currentPage = 'hot-deals';
    else if (path.includes('categories')) state.currentPage = 'categories';
    else if (path.includes('my-deals')) state.currentPage = 'my-deals';
    else if (path.includes('support')) state.currentPage = 'support';
    else if (path.includes('about')) state.currentPage = 'about';
    initIntro(); initMouseGlow(); initNavbar(); initLangToggle(); initAuthForms();
    await Promise.all([checkAuth(), loadData()]);
    renderPage();
    window.addEventListener('popstate', () => { const path = window.location.pathname; state.currentPage = path === '/' ? 'home' : path.substring(1); renderPage(); });
    document.querySelector('.login-prompt__close')?.addEventListener('click', hideLoginPrompt);
    document.querySelector('.login-prompt__btn')?.addEventListener('click', () => { hideLoginPrompt(); showAuthModal('login'); });
    document.querySelectorAll('.modal-overlay').forEach(overlay => overlay.addEventListener('click', (e) => { if (e.target === overlay) overlay.classList.remove('show'); }));
};

document.addEventListener('DOMContentLoaded', init);
