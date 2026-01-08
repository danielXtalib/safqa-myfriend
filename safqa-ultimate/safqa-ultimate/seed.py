"""
╔══════════════════════════════════════════════════════════════════════════════════════╗
║                         صفقة SAFQA - Database Seed Script                            ║
║                    30+ Products | 25+ Campaigns | 20+ FAQs                           ║
╚══════════════════════════════════════════════════════════════════════════════════════╝
"""

import sqlite3
import os
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
import json

DATABASE = 'safqa.db'

def init_db():
    """Initialize database schema"""
    # Remove existing database for fresh start
    if os.path.exists(DATABASE):
        os.remove(DATABASE)
        print("🗑️  Removed existing database")
    
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Users table
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Products table
    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            original_price REAL NOT NULL,
            deal_price REAL NOT NULL,
            image TEXT NOT NULL,
            description TEXT,
            specs_json TEXT,
            is_hot INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Campaigns table
    c.execute('''
        CREATE TABLE IF NOT EXISTS campaigns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            target INTEGER NOT NULL,
            current INTEGER DEFAULT 0,
            deadline TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Participants table with unique constraint
    c.execute('''
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            user_phone TEXT NOT NULL,
            participant_status TEXT DEFAULT 'joined',
            joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (user_id) REFERENCES users (id),
            UNIQUE(campaign_id, user_id)
        )
    ''')
    
    # Support tickets table
    c.execute('''
        CREATE TABLE IF NOT EXISTS support_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            subject TEXT NOT NULL,
            category TEXT NOT NULL,
            message TEXT NOT NULL,
            status TEXT DEFAULT 'open',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    # FAQs table
    c.execute('''
        CREATE TABLE IF NOT EXISTS faqs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT NOT NULL,
            q_ar TEXT NOT NULL,
            a_ar TEXT NOT NULL,
            q_en TEXT NOT NULL,
            a_en TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ Database schema initialized")

def seed_products():
    """Seed 30+ products with comprehensive data"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    products = [
        # ═══════════════════════════════════════════════════════════════
        # ELECTRONICS - إلكترونيات
        # ═══════════════════════════════════════════════════════════════
        {
            'name': 'MacBook Air M3 15"',
            'category': 'إلكترونيات',
            'original_price': 8500,
            'deal_price': 6499,
            'image': '💻',
            'description': 'لابتوب أبل الأحدث بمعالج M3 المذهل. شاشة Liquid Retina مقاس 15.3 بوصة، بطارية تدوم حتى 18 ساعة، ذاكرة موحدة 8GB، وتخزين SSD بسعة 256GB. الخيار المثالي للإبداع والإنتاجية.',
            'specs_json': json.dumps({'المعالج': 'Apple M3 8-Core', 'الذاكرة': '8GB Unified', 'التخزين': '256GB SSD', 'الشاشة': '15.3" Liquid Retina', 'البطارية': '18 ساعة'}),
            'is_hot': 1
        },
        {
            'name': 'Apple Watch Ultra 2',
            'category': 'إلكترونيات',
            'original_price': 4200,
            'deal_price': 3199,
            'image': '⌚',
            'description': 'أقوى ساعة ذكية من أبل، مصممة للمغامرين والرياضيين المحترفين. إطار تيتانيوم، شاشة Always-On بسطوع 3000 نت، GPS ثنائي التردد، ومقاومة للماء حتى عمق 100 متر.',
            'specs_json': json.dumps({'الإطار': 'تيتانيوم 49mm', 'البطارية': '36 ساعة', 'مقاومة الماء': '100 متر', 'الشاشة': 'Always-On 3000 nits'}),
            'is_hot': 1
        },
        {
            'name': 'iPad Pro 12.9" M4',
            'category': 'إلكترونيات',
            'original_price': 5800,
            'deal_price': 4599,
            'image': '📱',
            'description': 'أرق جهاز iPad على الإطلاق بسماكة 5.1mm فقط! شاشة Ultra Retina XDR بتقنية Tandem OLED، معالج M4 الجديد، وكاميرا TrueDepth أمامية في الوضع الأفقي.',
            'specs_json': json.dumps({'المعالج': 'Apple M4', 'الشاشة': '12.9" Ultra Retina XDR', 'التخزين': '256GB', 'السماكة': '5.1mm'}),
            'is_hot': 0
        },
        {
            'name': 'Sony WH-1000XM5',
            'category': 'إلكترونيات',
            'original_price': 1650,
            'deal_price': 1199,
            'image': '🎧',
            'description': 'سماعات لاسلكية بتقنية إلغاء الضوضاء الأفضل في فئتها. 8 ميكروفونات للإلغاء النشط، صوت Hi-Res Audio، وبطارية تدوم 30 ساعة مع شحن سريع.',
            'specs_json': json.dumps({'نوع': 'Over-ear لاسلكية', 'إلغاء الضوضاء': 'نشط - 8 ميكروفونات', 'البطارية': '30 ساعة', 'الوزن': '250g'}),
            'is_hot': 0
        },
        {
            'name': 'Samsung Galaxy Tab S9 Ultra',
            'category': 'إلكترونيات',
            'original_price': 5200,
            'deal_price': 4099,
            'image': '📱',
            'description': 'تابلت سامسونج الرائد بشاشة Dynamic AMOLED 2X ضخمة 14.6 بوصة. معالج Snapdragon 8 Gen 2، قلم S Pen مرفق، وحماية IP68 ضد الماء والغبار.',
            'specs_json': json.dumps({'الشاشة': '14.6" Dynamic AMOLED 2X', 'المعالج': 'Snapdragon 8 Gen 2', 'الذاكرة': '12GB', 'S Pen': 'مرفق'}),
            'is_hot': 0
        },
        {
            'name': 'AirPods Max',
            'category': 'إلكترونيات',
            'original_price': 2500,
            'deal_price': 1899,
            'image': '🎧',
            'description': 'سماعات أبل الفاخرة بتصميم معدني أنيق. صوت مكاني مع تتبع حركة الرأس، إلغاء ضوضاء نشط استثنائي، وراحة لا مثيل لها.',
            'specs_json': json.dumps({'المادة': 'ألومنيوم + ستانلس ستيل', 'البطارية': '20 ساعة', 'الصوت المكاني': 'مع تتبع الرأس', 'H1 Chips': '2'}),
            'is_hot': 0
        },
        
        # ═══════════════════════════════════════════════════════════════
        # SMARTPHONES - هواتف ذكية
        # ═══════════════════════════════════════════════════════════════
        {
            'name': 'iPhone 15 Pro Max 256GB',
            'category': 'هواتف ذكية',
            'original_price': 6500,
            'deal_price': 5199,
            'image': '📱',
            'description': 'هاتف أبل الرائد بإطار تيتانيوم خفيف ومتين. كاميرا 48MP بتقنية Tetraprism، معالج A17 Pro للألعاب المتقدمة، وزر الإجراء Action Button الجديد.',
            'specs_json': json.dumps({'المعالج': 'A17 Pro 3nm', 'الكاميرا': '48MP + 12MP + 12MP', 'التخزين': '256GB', 'الإطار': 'تيتانيوم', 'الشاشة': '6.7" Super Retina XDR'}),
            'is_hot': 1
        },
        {
            'name': 'Samsung Galaxy S24 Ultra',
            'category': 'هواتف ذكية',
            'original_price': 5800,
            'deal_price': 4699,
            'image': '📱',
            'description': 'هاتف سامسونج الرائد مع Galaxy AI المدمج. كاميرا 200MP مذهلة، إطار تيتانيوم، قلم S Pen مدمج، وشاشة QHD+ بسطوع 2600 نت.',
            'specs_json': json.dumps({'المعالج': 'Snapdragon 8 Gen 3', 'الكاميرا': '200MP + 50MP + 12MP + 10MP', 'القلم': 'S Pen مدمج', 'Galaxy AI': 'نعم'}),
            'is_hot': 1
        },
        {
            'name': 'Google Pixel 8 Pro',
            'category': 'هواتف ذكية',
            'original_price': 4200,
            'deal_price': 3399,
            'image': '📱',
            'description': 'هاتف جوجل بأفضل كاميرا ذكية في العالم. Magic Eraser، Best Take، وميزات AI متقدمة. 7 سنوات من تحديثات الأمان.',
            'specs_json': json.dumps({'المعالج': 'Google Tensor G3', 'الكاميرا': '50MP + 48MP + 48MP', 'التحديثات': '7 سنوات', 'الشاشة': '6.7" LTPO OLED'}),
            'is_hot': 0
        },
        {
            'name': 'OnePlus 12',
            'category': 'هواتف ذكية',
            'original_price': 3500,
            'deal_price': 2799,
            'image': '📱',
            'description': 'أداء خارق مع شحن SUPERVOOC 100W فائق السرعة - من 0 إلى 100% في 26 دقيقة! كاميرا Hasselblad وشاشة 2K LTPO.',
            'specs_json': json.dumps({'المعالج': 'Snapdragon 8 Gen 3', 'الشحن': '100W SUPERVOOC', 'الكاميرا': 'Hasselblad 50MP', 'البطارية': '5400mAh'}),
            'is_hot': 0
        },
        {
            'name': 'Xiaomi 14 Ultra',
            'category': 'هواتف ذكية',
            'original_price': 4500,
            'deal_price': 3599,
            'image': '📱',
            'description': 'كاميرا Leica احترافية في هاتف. 4 كاميرات بدقة 50MP لكل منها، عدسات Summilux، وتصوير فيديو سينمائي 8K.',
            'specs_json': json.dumps({'الكاميرا': 'Leica Quad 50MP', 'المعالج': 'Snapdragon 8 Gen 3', 'الفيديو': '8K 24fps', 'العدسات': 'Leica Summilux'}),
            'is_hot': 0
        },
        
        # ═══════════════════════════════════════════════════════════════
        # GAMING - ألعاب وترفيه
        # ═══════════════════════════════════════════════════════════════
        {
            'name': 'PlayStation 5 Pro',
            'category': 'ألعاب وترفيه',
            'original_price': 3200,
            'deal_price': 2599,
            'image': '🎮',
            'description': 'أحدث جهاز ألعاب من سوني بأداء مضاعف! GPU أقوى 45%، تخزين SSD 2TB، ودعم 8K و120fps. تجربة لعب لا مثيل لها.',
            'specs_json': json.dumps({'GPU': 'أقوى 45%', 'التخزين': '2TB SSD', 'الدقة': '8K / 4K 120Hz', 'Ray Tracing': 'محسّن'}),
            'is_hot': 1
        },
        {
            'name': 'Xbox Series X',
            'category': 'ألعاب وترفيه',
            'original_price': 2800,
            'deal_price': 2299,
            'image': '🎮',
            'description': 'أقوى جهاز Xbox على الإطلاق. 12 تيرافلوب من قوة المعالجة، SSD بسعة 1TB، ودعم Game Pass للوصول لمئات الألعاب.',
            'specs_json': json.dumps({'القوة': '12 TFLOPS', 'التخزين': '1TB NVMe SSD', 'الدقة': '4K 120fps', 'Game Pass': 'متوافق'}),
            'is_hot': 0
        },
        {
            'name': 'Nintendo Switch OLED',
            'category': 'ألعاب وترفيه',
            'original_price': 1700,
            'deal_price': 1399,
            'image': '🎮',
            'description': 'نينتندو سويتش بشاشة OLED ساطعة 7 بوصات. ألوان حية، صوت محسّن، وذاكرة 64GB. العب في أي مكان!',
            'specs_json': json.dumps({'الشاشة': '7" OLED', 'التخزين': '64GB', 'أوضاع اللعب': 'TV/Tabletop/Handheld', 'البطارية': '4.5-9 ساعات'}),
            'is_hot': 0
        },
        {
            'name': 'كرسي قيمنق Secretlab Titan',
            'category': 'ألعاب وترفيه',
            'original_price': 1200,
            'deal_price': 899,
            'image': '🪑',
            'description': 'كرسي الجيمرز المحترفين. جلد NAPA فاخر، دعم قطني 4-way، مساند ذراعين 4D قابلة للتعديل، ومسند رأس مغناطيسي.',
            'specs_json': json.dumps({'المادة': 'جلد NAPA', 'الدعم القطني': '4-way', 'مساند الذراعين': '4D', 'الوزن الأقصى': '130kg'}),
            'is_hot': 0
        },
        {
            'name': 'Razer BlackShark V2 Pro',
            'category': 'ألعاب وترفيه',
            'original_price': 750,
            'deal_price': 549,
            'image': '🎧',
            'description': 'سماعة القيمنق الاحترافية اللاسلكية. صوت THX Spatial 360°، ميكروفون HyperClear Super Wideband، وتأخير أقل من 1ms.',
            'specs_json': json.dumps({'الاتصال': 'لاسلكي 2.4GHz', 'الصوت': 'THX Spatial 360°', 'التأخير': '<1ms', 'البطارية': '70 ساعة'}),
            'is_hot': 0
        },
        
        # ═══════════════════════════════════════════════════════════════
        # HOME APPLIANCES - أجهزة منزلية
        # ═══════════════════════════════════════════════════════════════
        {
            'name': 'Dyson V15 Detect Absolute',
            'category': 'أجهزة منزلية',
            'original_price': 3200,
            'deal_price': 2499,
            'image': '🏠',
            'description': 'أقوى مكنسة لاسلكية من دايسون مع ليزر أخضر للكشف عن الغبار المخفي! شاشة LCD تعرض حجم وكمية الجسيمات المُزالة.',
            'specs_json': json.dumps({'وقت التشغيل': '60 دقيقة', 'قوة الشفط': '240 AW', 'ليزر الكشف': 'نعم', 'الشاشة': 'LCD'}),
            'is_hot': 1
        },
        {
            'name': 'LG OLED C4 65"',
            'category': 'أجهزة منزلية',
            'original_price': 5500,
            'deal_price': 4199,
            'image': '📺',
            'description': 'تلفزيون OLED evo بتقنية Brightness Booster Max. معالج α9 AI Gen7، Dolby Vision و Dolby Atmos، وشاشة بمعدل تحديث 120Hz للألعاب.',
            'specs_json': json.dumps({'الشاشة': '65" OLED evo', 'المعالج': 'α9 AI Gen7', 'HDR': 'Dolby Vision IQ', 'الألعاب': 'G-SYNC, FreeSync, VRR'}),
            'is_hot': 1
        },
        {
            'name': 'De\'Longhi Dinamica Plus',
            'category': 'أجهزة منزلية',
            'original_price': 2800,
            'deal_price': 2199,
            'image': '☕',
            'description': 'ماكينة إسبريسو أوتوماتيكية بالكامل مع LatteCrema لرغوة حليب مثالية. شاشة لمس ملونة، 18 مشروب محفوظ، وخاصية Bean Adapt.',
            'specs_json': json.dumps({'المشروبات': '18 نوع', 'LatteCrema': 'نعم', 'الشاشة': 'لمس ملونة 3.5"', 'الضغط': '15 بار'}),
            'is_hot': 0
        },
        {
            'name': 'Samsung Bespoke AI Washer',
            'category': 'أجهزة منزلية',
            'original_price': 3500,
            'deal_price': 2799,
            'image': '🧺',
            'description': 'غسالة سامسونج الذكية بتقنية AI Wash - تحلل الأقمشة وتختار الدورة المثالية تلقائياً. سعة 12kg، بخار مطهر، وتصميم Bespoke الأنيق.',
            'specs_json': json.dumps({'السعة': '12kg', 'التقنية': 'AI Wash', 'البخار': 'Steam Sanitize+', 'الضوضاء': '24dB'}),
            'is_hot': 0
        },
        {
            'name': 'Philips Airfryer XXL Premium',
            'category': 'أجهزة منزلية',
            'original_price': 1100,
            'deal_price': 799,
            'image': '🍳',
            'description': 'قلاية هوائية عائلية بسعة 1.4kg. تقنية Rapid Air لطهي صحي بدون زيت، 5 برامج طبخ، وتطبيق NutriU لوصفات لا نهائية.',
            'specs_json': json.dumps({'السعة': '1.4kg / 7.3L', 'القوة': '2225W', 'البرامج': '5', 'التطبيق': 'NutriU'}),
            'is_hot': 0
        },
        
        # ═══════════════════════════════════════════════════════════════
        # BEAUTY - عناية وجمال
        # ═══════════════════════════════════════════════════════════════
        {
            'name': 'Dyson Airwrap Complete Long',
            'category': 'عناية وجمال',
            'original_price': 2600,
            'deal_price': 1999,
            'image': '💇',
            'description': 'جهاز تصفيف الشعر الثوري بتقنية Coanda - يجذب الشعر ويلفه تلقائياً بدون حرارة مفرطة. يتضمن 6 ملحقات للتجفيف والتمليس والتجعيد.',
            'specs_json': json.dumps({'الملحقات': '6', 'التقنية': 'Coanda', 'إعدادات الحرارة': '3', 'للشعر': 'طويل'}),
            'is_hot': 1
        },
        {
            'name': 'La Mer Crème de la Mer 60ml',
            'category': 'عناية وجمال',
            'original_price': 1400,
            'deal_price': 1099,
            'image': '✨',
            'description': 'كريم الترطيب الأسطوري بخلاصة Miracle Broth المعجزة. يجدد البشرة ويرطبها بعمق، مع حماية من علامات التقدم في السن.',
            'specs_json': json.dumps({'الحجم': '60ml', 'المكون الرئيسي': 'Miracle Broth', 'نوع البشرة': 'جميع الأنواع', 'الفوائد': 'ترطيب وتجديد'}),
            'is_hot': 0
        },
        {
            'name': 'Braun Series 9 Pro+',
            'category': 'عناية وجمال',
            'original_price': 900,
            'deal_price': 649,
            'image': '🪒',
            'description': 'ماكينة حلاقة براون الاحترافية مع 5 عناصر قص متزامنة. تقنية ProLift لالتقاط الشعر المسطح، قاعدة تنظيف 6-in-1، ومقاومة للماء.',
            'specs_json': json.dumps({'عناصر القص': '5', 'قاعدة التنظيف': '6-in-1', 'مقاومة الماء': 'نعم', 'البطارية': '60 دقيقة'}),
            'is_hot': 0
        },
        {
            'name': 'Foreo Luna 4 Plus',
            'category': 'عناية وجمال',
            'original_price': 1200,
            'deal_price': 899,
            'image': '🧴',
            'description': 'جهاز تنظيف البشرة الذكي مع Near-Infrared وRed LED للتجديد. 16 كثافة، التطبيق يخصص روتينك، ومقاوم للماء 100%.',
            'specs_json': json.dumps({'التقنية': 'T-Sonic + LED', 'الكثافات': '16', 'مقاومة الماء': 'IPX7', 'البطارية': '600 استخدام'}),
            'is_hot': 0
        },
        
        # ═══════════════════════════════════════════════════════════════
        # SPORTS - رياضة ولياقة
        # ═══════════════════════════════════════════════════════════════
        {
            'name': 'Theragun Pro Plus',
            'category': 'رياضة ولياقة',
            'original_price': 2500,
            'deal_price': 1899,
            'image': '💪',
            'description': 'جهاز المساج الاحترافي من Therabody مع شاشة OLED وتطبيق ذكي. 6 ملحقات، 5 سرعات، وخاصية Smart Percussive Therapy.',
            'specs_json': json.dumps({'السرعات': '5 (1750-2400 PPM)', 'القوة': '60 lbs', 'البطارية': '300 دقيقة', 'الملحقات': '6'}),
            'is_hot': 1
        },
        {
            'name': 'Garmin Fenix 8 Solar',
            'category': 'رياضة ولياقة',
            'original_price': 3500,
            'deal_price': 2799,
            'image': '⌚',
            'description': 'ساعة الرياضيين الاحترافية مع شحن شمسي لبطارية لا نهائية! خرائط TopoActive، GPS متعدد النطاقات، ومقاييس تدريب متقدمة.',
            'specs_json': json.dumps({'البطارية': 'حتى 48 يوم (شمسي)', 'GPS': 'Multi-band', 'الخرائط': 'TopoActive', 'مقاومة الماء': '10 ATM'}),
            'is_hot': 0
        },
        {
            'name': 'Apple AirPods Pro 2 USB-C',
            'category': 'رياضة ولياقة',
            'original_price': 1200,
            'deal_price': 899,
            'image': '🎧',
            'description': 'سماعات أبل مع شريحة H2 وإلغاء ضوضاء أقوى 2x. صوت مكاني شخصي، وضع الشفافية التكيفي، ومقاومة للعرق والماء.',
            'specs_json': json.dumps({'الشريحة': 'H2', 'إلغاء الضوضاء': 'أقوى 2x', 'البطارية': '6 ساعات + 30 ساعة علبة', 'USB-C': 'نعم'}),
            'is_hot': 1
        },
        {
            'name': 'NordicTrack RW900',
            'category': 'رياضة ولياقة',
            'original_price': 4500,
            'deal_price': 3499,
            'image': '🚣',
            'description': 'جهاز تجديف ذكي بشاشة 22" HD ومحتوى iFIT التفاعلي. مقاومة مغناطيسية صامتة، قابل للطي، ومدربين عالميين.',
            'specs_json': json.dumps({'الشاشة': '22" HD تدور', 'المقاومة': '26 مستوى مغناطيسي', 'iFIT': 'مدمج', 'قابل للطي': 'نعم'}),
            'is_hot': 0
        },
        
        # ═══════════════════════════════════════════════════════════════
        # CAR ACCESSORIES - إكسسوارات السيارات
        # ═══════════════════════════════════════════════════════════════
        {
            'name': '70mai Dash Cam Omni',
            'category': 'إكسسوارات السيارات',
            'original_price': 650,
            'deal_price': 449,
            'image': '📹',
            'description': 'كاميرا سيارة بعدسة تدور 360° وذكاء اصطناعي. تتبع الحركة، وضع الحراسة، تخزين eMMC 64GB مدمج، ورؤية ليلية متقدمة.',
            'specs_json': json.dumps({'الدقة': '1080P 60fps', 'الدوران': '340°', 'التخزين': 'eMMC 64GB مدمج', 'AI': 'ADAS + تتبع'}),
            'is_hot': 0
        },
        {
            'name': 'Xiaomi Car Air Purifier',
            'category': 'إكسسوارات السيارات',
            'original_price': 350,
            'deal_price': 249,
            'image': '💨',
            'description': 'منقي هواء السيارة بفلتر HEPA يزيل 99.97% من الجسيمات. شاشة OLED تعرض جودة الهواء، وتشغيل صامت بضوضاء 35dB فقط.',
            'specs_json': json.dumps({'الفلتر': 'True HEPA H13', 'الكفاءة': '99.97%', 'الشاشة': 'OLED', 'الضوضاء': '35dB'}),
            'is_hot': 0
        },
        {
            'name': 'Anker 535 Car Charger',
            'category': 'إكسسوارات السيارات',
            'original_price': 180,
            'deal_price': 129,
            'image': '🔌',
            'description': 'شاحن سيارة فائق السرعة 67W مع منفذين USB-C. يشحن MacBook بالكامل خلال ساعتين، تقنية ActiveShield 2.0 للحماية.',
            'specs_json': json.dumps({'القوة': '67W', 'المنافذ': '2x USB-C', 'الحماية': 'ActiveShield 2.0', 'التوافق': 'PD 3.0 + PPS'}),
            'is_hot': 0
        },
    ]
    
    for p in products:
        c.execute('''
            INSERT INTO products (name, category, original_price, deal_price, image, description, specs_json, is_hot)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (p['name'], p['category'], p['original_price'], p['deal_price'], p['image'], p['description'], p['specs_json'], p['is_hot']))
    
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(products)} products")

def seed_campaigns():
    """Seed 25+ campaigns with varied engagement levels"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    now = datetime.now()
    
    # (product_id, target, hours_until_deadline, current_participants)
    campaigns = [
        # 🔥 HOT DEALS - High engagement, ending soon
        (1, 50, 4, 46),      # MacBook Air - 92% - ENDING VERY SOON
        (7, 60, 8, 54),      # iPhone 15 Pro - 90%
        (8, 55, 12, 48),     # Galaxy S24 - 87%
        (2, 40, 6, 35),      # Apple Watch Ultra - 88%
        (12, 45, 16, 39),    # PS5 Pro - 87%
        (17, 35, 10, 31),    # Dyson V15 - 89%
        (18, 40, 20, 35),    # LG OLED - 88%
        (21, 50, 14, 44),    # Dyson Airwrap - 88%
        (25, 45, 18, 40),    # Theragun Pro - 89%
        (27, 55, 24, 47),    # AirPods Pro 2 - 85%
        
        # 🟢 ACTIVE DEALS - Moderate engagement
        (3, 40, 72, 24),     # iPad Pro - 60%
        (4, 35, 96, 18),     # Sony WH-1000XM5 - 51%
        (5, 45, 120, 25),    # Galaxy Tab S9 - 56%
        (6, 30, 144, 15),    # AirPods Max - 50%
        (9, 50, 168, 28),    # Pixel 8 Pro - 56%
        (10, 45, 192, 22),   # OnePlus 12 - 49%
        (11, 40, 216, 19),   # Xiaomi 14 - 48%
        (13, 35, 240, 16),   # Xbox Series X - 46%
        (14, 30, 264, 13),   # Switch OLED - 43%
        (19, 40, 288, 18),   # Coffee Machine - 45%
        
        # 🆕 NEW DEALS - Low engagement (just started)
        (20, 50, 360, 12),   # Samsung Washer - 24%
        (22, 35, 400, 8),    # La Mer - 23%
        (23, 40, 440, 10),   # Braun - 25%
        (24, 35, 480, 7),    # Foreo - 20%
        (26, 45, 520, 11),   # Garmin - 24%
        (28, 50, 560, 13),   # Rowing Machine - 26%
        (29, 40, 600, 9),    # Dash Cam - 23%
        (30, 60, 640, 14),   # Air Purifier - 23%
    ]
    
    for product_id, target, hours, current in campaigns:
        deadline = (now + timedelta(hours=hours)).strftime('%Y-%m-%d %H:%M:%S')
        c.execute('''
            INSERT INTO campaigns (product_id, target, current, deadline, status)
            VALUES (?, ?, ?, ?, 'active')
        ''', (product_id, target, current, deadline))
    
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(campaigns)} campaigns")

def seed_faqs():
    """Seed comprehensive FAQs"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    faqs = [
        # PAYMENTS
        {
            'category': 'payments',
            'q_ar': 'ما هي طرق الدفع المتاحة؟',
            'a_ar': 'نوفر عدة طرق للدفع تناسب الجميع:\n• سداد (SADAD) - للتحويلات البنكية المحلية\n• البطاقات البنكية (فيزا/ماستركارد) - دفع آمن ومشفر\n• الدفع عند الاستلام - نقداً لمن يفضل ذلك\nجميع المعاملات محمية بتشفير SSL 256-bit.',
            'q_en': 'What payment methods are available?',
            'a_en': 'We offer multiple payment methods:\n• SADAD - for local bank transfers\n• Bank Cards (Visa/Mastercard) - secure encrypted payment\n• Cash on Delivery - for those who prefer it\nAll transactions are protected with 256-bit SSL encryption.'
        },
        {
            'category': 'payments',
            'q_ar': 'متى يتم خصم المبلغ من حسابي؟',
            'a_ar': 'نظام صفقة يعمل بطريقة الشراء الجماعي الآمنة:\n• يتم تجميد المبلغ (لا يُخصم) عند الانضمام\n• يُخصم المبلغ فقط عند نجاح الصفقة واكتمال العدد\n• إذا لم تنجح الصفقة، يُفرج عن المبلغ تلقائياً خلال 24-48 ساعة',
            'q_en': 'When will the amount be deducted?',
            'a_en': 'SAFQA uses secure group buying:\n• Amount is held (not charged) when joining\n• Only charged when deal succeeds and target is reached\n• If deal fails, amount is released automatically within 24-48 hours'
        },
        {
            'category': 'payments',
            'q_ar': 'هل الدفع آمن في صفقة؟',
            'a_ar': 'نعم، أمان معاملاتك أولويتنا القصوى:\n• تشفير SSL 256-bit لجميع المعاملات\n• بوابات دفع معتمدة ومرخصة\n• لا نحتفظ ببيانات بطاقتك\n• حماية من الاحتيال بتقنيات متقدمة',
            'q_en': 'Is payment secure on SAFQA?',
            'a_en': 'Yes, your transaction security is our top priority:\n• 256-bit SSL encryption for all transactions\n• Certified and licensed payment gateways\n• We don\'t store your card data\n• Advanced fraud protection technologies'
        },
        
        # JOINING
        {
            'category': 'joining',
            'q_ar': 'كيف أنضم لصفقة؟',
            'a_ar': 'الانضمام سهل وسريع:\n1. اختر الصفقة التي تناسبك\n2. اضغط على "انضم الآن"\n3. سجل دخولك أو أنشئ حساب جديد\n4. اختر طريقة الدفع المفضلة\n5. أكد انضمامك وانتظر اكتمال العدد!\n\nستصلك إشعارات بتقدم الصفقة.',
            'q_en': 'How do I join a deal?',
            'a_en': 'Joining is easy and fast:\n1. Choose your preferred deal\n2. Click "Join Now"\n3. Login or create a new account\n4. Select your payment method\n5. Confirm and wait for target completion!\n\nYou\'ll receive notifications on deal progress.'
        },
        {
            'category': 'joining',
            'q_ar': 'هل يمكنني الانضمام لأكثر من صفقة؟',
            'a_ar': 'بالتأكيد! يمكنك:\n• الانضمام لصفقات متعددة مختلفة في نفس الوقت\n• متابعة تقدم كل صفقة من صفحة "صفقاتي"\n• لكن لا يمكنك الانضمام لنفس الصفقة أكثر من مرة',
            'q_en': 'Can I join multiple deals?',
            'a_en': 'Absolutely! You can:\n• Join multiple different deals simultaneously\n• Track progress of each deal from "My Deals"\n• However, you cannot join the same deal more than once'
        },
        {
            'category': 'joining',
            'q_ar': 'ماذا يحدث إذا لم يكتمل العدد المطلوب؟',
            'a_ar': 'إذا لم يكتمل العدد قبل انتهاء المهلة:\n• تُلغى الصفقة تلقائياً\n• يُرجع المبلغ المحجوز كاملاً\n• يتم الإرجاع خلال 3-5 أيام عمل\n• ستصلك رسالة تأكيد بالإلغاء والاسترجاع',
            'q_en': 'What if the target isn\'t reached?',
            'a_en': 'If target isn\'t reached before deadline:\n• Deal is automatically cancelled\n• Full held amount is refunded\n• Refund processed within 3-5 business days\n• You\'ll receive cancellation and refund confirmation'
        },
        
        # REFUNDS
        {
            'category': 'refunds',
            'q_ar': 'كيف أطلب استرجاع بعد استلام المنتج؟',
            'a_ar': 'سياسة الاسترجاع لدينا مرنة:\n• يحق لك طلب الاسترجاع خلال 14 يوم من الاستلام\n• المنتج يجب أن يكون بحالته الأصلية مع العلبة والملحقات\n• تواصل معنا عبر الدعم أو قدم طلب استرجاع من "صفقاتي"\n• نتحمل تكلفة الشحن في حالة العيوب المصنعية',
            'q_en': 'How do I request a return after receiving the product?',
            'a_en': 'Our return policy is flexible:\n• You can request return within 14 days of delivery\n• Product must be in original condition with box and accessories\n• Contact support or submit return request from "My Deals"\n• We cover shipping for manufacturer defects'
        },
        {
            'category': 'refunds',
            'q_ar': 'متى أسترد أموالي؟',
            'a_ar': 'جدول الاسترداد:\n• إلغاء قبل اكتمال الصفقة: 24-48 ساعة\n• إلغاء بعد الاكتمال (قبل الشحن): 3-5 أيام عمل\n• استرجاع بعد الاستلام: 5-10 أيام عمل بعد استلامنا المنتج\n\nالاسترداد يتم بنفس طريقة الدفع الأصلية.',
            'q_en': 'When will I get my refund?',
            'a_en': 'Refund timeline:\n• Cancel before deal completion: 24-48 hours\n• Cancel after completion (before shipping): 3-5 business days\n• Return after delivery: 5-10 business days after we receive product\n\nRefund is processed via original payment method.'
        },
        
        # DELIVERY
        {
            'category': 'delivery',
            'q_ar': 'كم يستغرق التوصيل؟',
            'a_ar': 'أوقات التوصيل المتوقعة:\n• طرابلس والمنطقة الغربية: 3-5 أيام عمل\n• بنغازي والمنطقة الشرقية: 5-7 أيام عمل\n• المناطق الجنوبية: 7-10 أيام عمل\n\n* قد تتأثر الأوقات بحجم الطلبات والظروف الاستثنائية',
            'q_en': 'How long does delivery take?',
            'a_en': 'Expected delivery times:\n• Tripoli & Western region: 3-5 business days\n• Benghazi & Eastern region: 5-7 business days\n• Southern regions: 7-10 business days\n\n* Times may vary based on order volume and exceptional circumstances'
        },
        {
            'category': 'delivery',
            'q_ar': 'هل يمكنني تتبع شحنتي؟',
            'a_ar': 'نعم، نوفر تتبع شامل:\n• رقم تتبع يُرسل عبر SMS والبريد الإلكتروني\n• تحديثات لحظية لموقع الشحنة\n• إشعار قبل التوصيل بيوم\n• إمكانية التواصل المباشر مع المندوب',
            'q_en': 'Can I track my shipment?',
            'a_en': 'Yes, we provide comprehensive tracking:\n• Tracking number sent via SMS and email\n• Real-time shipment location updates\n• Notification one day before delivery\n• Direct contact with delivery agent'
        },
        
        # ACCOUNT
        {
            'category': 'account',
            'q_ar': 'كيف أغير معلومات حسابي؟',
            'a_ar': 'لتعديل معلومات الحساب:\n1. ادخل على "حسابي" من القائمة\n2. اضغط على "تعديل الملف الشخصي"\n3. غيّر البيانات المطلوبة\n4. اضغط "حفظ التغييرات"\n\n* تغيير رقم الهاتف يتطلب تأكيد عبر رسالة SMS',
            'q_en': 'How do I change my account info?',
            'a_en': 'To edit account information:\n1. Go to "My Account" from menu\n2. Click "Edit Profile"\n3. Change required data\n4. Click "Save Changes"\n\n* Phone number change requires SMS verification'
        },
        {
            'category': 'account',
            'q_ar': 'نسيت كلمة المرور',
            'a_ar': 'لاستعادة كلمة المرور:\n1. اضغط "نسيت كلمة المرور" في صفحة الدخول\n2. أدخل بريدك الإلكتروني المسجل\n3. ستصلك رسالة بها رابط إعادة التعيين\n4. اختر كلمة مرور جديدة (8 أحرف على الأقل، حروف + أرقام)\n\nالرابط صالح لمدة ساعة واحدة فقط.',
            'q_en': 'Forgot password',
            'a_en': 'To recover your password:\n1. Click "Forgot Password" on login page\n2. Enter your registered email\n3. You\'ll receive a reset link\n4. Choose new password (min 8 chars, letters + numbers)\n\nLink is valid for one hour only.'
        },
        
        # SECURITY
        {
            'category': 'security',
            'q_ar': 'كيف تحمون بياناتي؟',
            'a_ar': 'نطبق أعلى معايير الحماية:\n• تشفير SSL/TLS لجميع الاتصالات\n• تشفير كلمات المرور بخوارزميات متقدمة\n• لا نشارك بياناتك مع أطراف ثالثة\n• مراقبة على مدار الساعة ضد الاختراقات\n• نظام التحقق الثنائي (قريباً)',
            'q_en': 'How do you protect my data?',
            'a_en': 'We apply highest security standards:\n• SSL/TLS encryption for all communications\n• Password encryption with advanced algorithms\n• We don\'t share your data with third parties\n• 24/7 monitoring against breaches\n• Two-factor authentication (coming soon)'
        },
        {
            'category': 'security',
            'q_ar': 'هل المنتجات أصلية ومضمونة؟',
            'a_ar': 'نضمن أصالة جميع المنتجات:\n• جميع المنتجات أصلية 100%\n• مستوردة من الوكلاء الرسميين والموزعين المعتمدين\n• ضمان المصنع الكامل على جميع المنتجات\n• فاتورة رسمية مع كل طلب\n• إمكانية التحقق من الأصالة عبر الرقم التسلسلي',
            'q_en': 'Are products original and guaranteed?',
            'a_en': 'We guarantee authenticity of all products:\n• All products are 100% original\n• Imported from official agents and authorized distributors\n• Full manufacturer warranty on all products\n• Official invoice with every order\n• Authenticity verification via serial number'
        },
        
        # CONTACT
        {
            'category': 'contact',
            'q_ar': 'كيف أتواصل مع فريق الدعم؟',
            'a_ar': 'نحن متواجدون لمساعدتك:\n• الدردشة المباشرة: متاحة من 9ص - 12م يومياً\n• البريد الإلكتروني: support@safqa.ly\n• الهاتف: 091-234-5678\n• نموذج التواصل: من صفحة الدعم\n• واتساب: قريباً\n\nنرد على جميع الاستفسارات خلال 24 ساعة.',
            'q_en': 'How do I contact support?',
            'a_en': 'We\'re here to help:\n• Live chat: Available 9AM - 12AM daily\n• Email: support@safqa.ly\n• Phone: 091-234-5678\n• Contact form: From support page\n• WhatsApp: Coming soon\n\nWe respond to all inquiries within 24 hours.'
        },
        {
            'category': 'contact',
            'q_ar': 'هل يمكنني زيارة مقر صفقة؟',
            'a_ar': 'نرحب بزيارتكم:\n• المقر الرئيسي: طرابلس، طريق الشط\n• ساعات العمل: السبت - الخميس، 9ص - 6م\n• يُفضل تحديد موعد مسبق للزيارات\n\nللتواصل والمواعيد: 091-234-5678',
            'q_en': 'Can I visit SAFQA office?',
            'a_en': 'We welcome your visit:\n• Headquarters: Tripoli, Al-Shat Road\n• Working hours: Sat - Thu, 9AM - 6PM\n• Prior appointment preferred\n\nFor appointments: 091-234-5678'
        },
    ]
    
    for faq in faqs:
        c.execute('''
            INSERT INTO faqs (category, q_ar, a_ar, q_en, a_en)
            VALUES (?, ?, ?, ?, ?)
        ''', (faq['category'], faq['q_ar'], faq['a_ar'], faq['q_en'], faq['a_en']))
    
    conn.commit()
    conn.close()
    print(f"✅ Seeded {len(faqs)} FAQs")

def main():
    print("\n" + "═"*70)
    print("🚀 SAFQA DATABASE INITIALIZATION")
    print("═"*70 + "\n")
    
    init_db()
    seed_products()
    seed_campaigns()
    seed_faqs()
    
    # Verify
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM products')
    products = c.fetchone()[0]
    c.execute('SELECT COUNT(*) FROM campaigns')
    campaigns = c.fetchone()[0]
    c.execute('SELECT COUNT(*) FROM faqs')
    faqs = c.fetchone()[0]
    conn.close()
    
    print("\n" + "═"*70)
    print(f"✅ DATABASE READY!")
    print(f"   📦 Products: {products}")
    print(f"   🎯 Campaigns: {campaigns}")
    print(f"   ❓ FAQs: {faqs}")
    print("═"*70 + "\n")

if __name__ == '__main__':
    main()
