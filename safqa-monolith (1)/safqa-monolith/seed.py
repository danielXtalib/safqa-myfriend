"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                     صفقة SAFQA - Database Seed Script                          ║
║                     25+ Products | 20+ Campaigns | FAQs                         ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

import sqlite3
import os
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
import random
import json

DATABASE = 'safqa.db'

def init_db():
    """Initialize database schema"""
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
            deadline TIMESTAMP NOT NULL,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products (id)
        )
    ''')
    
    # Participants table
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
    """Seed 25+ products with realistic data"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Check if already seeded
    c.execute('SELECT COUNT(*) FROM products')
    if c.fetchone()[0] > 0:
        print("⏭️  Products already seeded, skipping...")
        conn.close()
        return
    
    products = [
        # Electronics (إلكترونيات)
        {
            'name': 'MacBook Air M3',
            'category': 'إلكترونيات',
            'original_price': 7500,
            'deal_price': 5999,
            'image': '💻',
            'description': 'أحدث لابتوب من أبل بمعالج M3 الخارق. شاشة Liquid Retina 13.6 بوصة، بطارية تدوم 18 ساعة، وأداء استثنائي للمهام اليومية والإبداعية.',
            'specs_json': json.dumps({'processor': 'Apple M3', 'ram': '8GB', 'storage': '256GB SSD', 'display': '13.6" Liquid Retina'}),
            'is_hot': 1
        },
        {
            'name': 'Apple Watch Ultra 2',
            'category': 'إلكترونيات',
            'original_price': 3800,
            'deal_price': 2999,
            'image': '⌚',
            'description': 'ساعة ذكية للمغامرين والرياضيين. GPS دقيق، بطارية 36 ساعة، مقاومة للماء حتى 100 متر.',
            'specs_json': json.dumps({'display': '49mm', 'battery': '36 hours', 'water_resistance': '100m'}),
            'is_hot': 1
        },
        {
            'name': 'iPad Pro 12.9"',
            'category': 'إلكترونيات',
            'original_price': 5200,
            'deal_price': 4200,
            'image': '📱',
            'description': 'أقوى آيباد على الإطلاق مع شاشة Liquid Retina XDR ومعالج M2. مثالي للإبداع والإنتاجية.',
            'specs_json': json.dumps({'processor': 'Apple M2', 'display': '12.9" Liquid Retina XDR', 'storage': '128GB'}),
            'is_hot': 0
        },
        {
            'name': 'Sony WH-1000XM5',
            'category': 'إلكترونيات',
            'original_price': 1500,
            'deal_price': 1150,
            'image': '🎧',
            'description': 'أفضل سماعات لاسلكية في العالم مع إلغاء ضوضاء متقدم وجودة صوت استثنائية.',
            'specs_json': json.dumps({'type': 'Over-ear', 'anc': 'Yes', 'battery': '30 hours'}),
            'is_hot': 0
        },
        {
            'name': 'Samsung Galaxy Tab S9 Ultra',
            'category': 'إلكترونيات',
            'original_price': 4800,
            'deal_price': 3899,
            'image': '📱',
            'description': 'تابلت سامسونج الأضخم بشاشة 14.6 بوصة Super AMOLED وقلم S Pen.',
            'specs_json': json.dumps({'display': '14.6" Super AMOLED', 'processor': 'Snapdragon 8 Gen 2', 'ram': '12GB'}),
            'is_hot': 0
        },
        
        # Smartphones (هواتف ذكية)
        {
            'name': 'iPhone 15 Pro Max',
            'category': 'هواتف ذكية',
            'original_price': 6200,
            'deal_price': 4999,
            'image': '📱',
            'description': 'أحدث هاتف من أبل مع كاميرا 48MP وإطار تيتانيوم. معالج A17 Pro الأسرع.',
            'specs_json': json.dumps({'processor': 'A17 Pro', 'camera': '48MP', 'storage': '256GB', 'display': '6.7" Super Retina XDR'}),
            'is_hot': 1
        },
        {
            'name': 'Samsung Galaxy S24 Ultra',
            'category': 'هواتف ذكية',
            'original_price': 5500,
            'deal_price': 4500,
            'image': '📱',
            'description': 'هاتف سامسونج الرائد مع Galaxy AI وكاميرا 200MP وقلم S Pen مدمج.',
            'specs_json': json.dumps({'processor': 'Snapdragon 8 Gen 3', 'camera': '200MP', 'display': '6.8" QHD+ AMOLED'}),
            'is_hot': 1
        },
        {
            'name': 'Google Pixel 8 Pro',
            'category': 'هواتف ذكية',
            'original_price': 3800,
            'deal_price': 3100,
            'image': '📱',
            'description': 'أفضل كاميرا هاتف مع Magic Eraser وميزات AI المتقدمة من جوجل.',
            'specs_json': json.dumps({'processor': 'Tensor G3', 'camera': '50MP', 'display': '6.7" LTPO OLED'}),
            'is_hot': 0
        },
        {
            'name': 'OnePlus 12',
            'category': 'هواتف ذكية',
            'original_price': 3200,
            'deal_price': 2600,
            'image': '📱',
            'description': 'أداء خارق مع شحن 100W فائق السرعة. شاشة 120Hz وكاميرا Hasselblad.',
            'specs_json': json.dumps({'processor': 'Snapdragon 8 Gen 3', 'charging': '100W', 'display': '6.82" 2K AMOLED'}),
            'is_hot': 0
        },
        {
            'name': 'Xiaomi 14 Ultra',
            'category': 'هواتف ذكية',
            'original_price': 4200,
            'deal_price': 3400,
            'image': '📱',
            'description': 'كاميرا Leica احترافية في هاتف. أداء رائد وتصميم فاخر.',
            'specs_json': json.dumps({'camera': 'Leica 50MP', 'processor': 'Snapdragon 8 Gen 3', 'charging': '90W'}),
            'is_hot': 0
        },
        
        # Gaming (ألعاب وترفيه)
        {
            'name': 'PlayStation 5 Slim',
            'category': 'ألعاب وترفيه',
            'original_price': 2800,
            'deal_price': 2299,
            'image': '🎮',
            'description': 'أحدث جهاز ألعاب من سوني بتصميم أنحف. تجربة لعب مذهلة بدقة 4K.',
            'specs_json': json.dumps({'storage': '1TB SSD', 'resolution': '4K 120Hz', 'ray_tracing': 'Yes'}),
            'is_hot': 1
        },
        {
            'name': 'Xbox Series X',
            'category': 'ألعاب وترفيه',
            'original_price': 2600,
            'deal_price': 2150,
            'image': '🎮',
            'description': 'أقوى جهاز ألعاب من مايكروسوفت مع Game Pass. ألعاب بدقة 4K حقيقية.',
            'specs_json': json.dumps({'storage': '1TB SSD', 'resolution': '4K 120Hz', 'game_pass': 'Compatible'}),
            'is_hot': 0
        },
        {
            'name': 'Nintendo Switch OLED',
            'category': 'ألعاب وترفيه',
            'original_price': 1600,
            'deal_price': 1299,
            'image': '🎮',
            'description': 'نينتندو سويتش بشاشة OLED رائعة 7 بوصات. العب في أي مكان.',
            'specs_json': json.dumps({'display': '7" OLED', 'storage': '64GB', 'modes': 'TV/Tabletop/Handheld'}),
            'is_hot': 0
        },
        {
            'name': 'Gaming Chair Pro',
            'category': 'ألعاب وترفيه',
            'original_price': 850,
            'deal_price': 599,
            'image': '🪑',
            'description': 'كرسي قيمنق مريح للجلسات الطويلة. دعم لومبار ومساند للذراعين قابلة للتعديل.',
            'specs_json': json.dumps({'material': 'PU Leather', 'max_weight': '150kg', 'recline': '180°'}),
            'is_hot': 0
        },
        {
            'name': 'Razer Kraken V3',
            'category': 'ألعاب وترفيه',
            'original_price': 550,
            'deal_price': 399,
            'image': '🎧',
            'description': 'سماعة قيمنق احترافية مع صوت محيطي 7.1 وميكروفون عالي الجودة.',
            'specs_json': json.dumps({'type': 'Gaming Headset', 'surround': '7.1', 'rgb': 'Yes'}),
            'is_hot': 0
        },
        
        # Home Appliances (أجهزة منزلية)
        {
            'name': 'Dyson V15 Detect',
            'category': 'أجهزة منزلية',
            'original_price': 2800,
            'deal_price': 2199,
            'image': '🏠',
            'description': 'أقوى مكنسة لاسلكية مع ليزر للكشف عن الغبار الخفي. تنظيف ذكي.',
            'specs_json': json.dumps({'runtime': '60 min', 'suction': '230 AW', 'display': 'LCD'}),
            'is_hot': 0
        },
        {
            'name': 'LG OLED TV 65"',
            'category': 'أجهزة منزلية',
            'original_price': 4500,
            'deal_price': 3599,
            'image': '📺',
            'description': 'تلفزيون OLED بدقة 4K مع Dolby Vision و Dolby Atmos. ألوان مذهلة.',
            'specs_json': json.dumps({'display': '65" 4K OLED', 'hdr': 'Dolby Vision', 'refresh': '120Hz'}),
            'is_hot': 1
        },
        {
            'name': 'Nespresso Vertuo',
            'category': 'أجهزة منزلية',
            'original_price': 1200,
            'deal_price': 899,
            'image': '☕',
            'description': 'ماكينة قهوة احترافية مع 5 أحجام أكواب. قهوة مثالية كل مرة.',
            'specs_json': json.dumps({'cup_sizes': 5, 'pressure': '19 bar', 'milk_frother': 'Included'}),
            'is_hot': 0
        },
        {
            'name': 'Samsung Washing Machine',
            'category': 'أجهزة منزلية',
            'original_price': 2200,
            'deal_price': 1750,
            'image': '🧺',
            'description': 'غسالة سامسونج 10 كيلو مع AI Control وتقنية EcoBubble.',
            'specs_json': json.dumps({'capacity': '10kg', 'technology': 'EcoBubble', 'ai': 'Yes'}),
            'is_hot': 0
        },
        {
            'name': 'Philips Air Fryer XXL',
            'category': 'أجهزة منزلية',
            'original_price': 950,
            'deal_price': 699,
            'image': '🍳',
            'description': 'قلاية هوائية كبيرة للعائلة. طهي صحي بدون زيت.',
            'specs_json': json.dumps({'capacity': '7.3L', 'power': '2200W', 'programs': 5}),
            'is_hot': 0
        },
        
        # Beauty (عناية وجمال)
        {
            'name': 'Dyson Airwrap',
            'category': 'عناية وجمال',
            'original_price': 2400,
            'deal_price': 1899,
            'image': '💇',
            'description': 'جهاز تصفيف الشعر الأكثر مبيعاً في العالم. تجعيد وتنعيم بدون حرارة مفرطة.',
            'specs_json': json.dumps({'attachments': 6, 'technology': 'Coanda', 'heat_control': 'Intelligent'}),
            'is_hot': 1
        },
        {
            'name': 'La Mer Moisturizer',
            'category': 'عناية وجمال',
            'original_price': 1200,
            'deal_price': 950,
            'image': '✨',
            'description': 'كريم لا مير الفاخر للبشرة المثالية. ترطيب عميق وتجديد البشرة.',
            'specs_json': json.dumps({'size': '60ml', 'type': 'Moisturizer', 'skin_type': 'All'}),
            'is_hot': 0
        },
        {
            'name': 'Braun Series 9',
            'category': 'عناية وجمال',
            'original_price': 650,
            'deal_price': 480,
            'image': '🪒',
            'description': 'ماكينة حلاقة براون الاحترافية. حلاقة ناعمة وآمنة على البشرة.',
            'specs_json': json.dumps({'technology': 'Sonic', 'waterproof': 'Yes', 'battery': '60 min'}),
            'is_hot': 0
        },
        {
            'name': 'Foreo Luna 4',
            'category': 'عناية وجمال',
            'original_price': 890,
            'deal_price': 699,
            'image': '🧴',
            'description': 'جهاز تنظيف البشرة الذكي بتقنية T-Sonic. بشرة نظيفة ومشرقة.',
            'specs_json': json.dumps({'technology': 'T-Sonic', 'waterproof': 'Yes', 'charging': 'USB-C'}),
            'is_hot': 0
        },
        
        # Sports (رياضة ولياقة)
        {
            'name': 'Theragun Pro',
            'category': 'رياضة ولياقة',
            'original_price': 2200,
            'deal_price': 1699,
            'image': '💪',
            'description': 'جهاز مساج احترافي للرياضيين. استرخاء عضلي عميق وتعافي سريع.',
            'specs_json': json.dumps({'speed': '5 levels', 'force': '60 lbs', 'battery': '300 min'}),
            'is_hot': 1
        },
        {
            'name': 'Apple AirPods Pro 2',
            'category': 'رياضة ولياقة',
            'original_price': 1100,
            'deal_price': 899,
            'image': '🎧',
            'description': 'سماعات أبل مع إلغاء ضوضاء متقدم. صوت مكاني وشحن USB-C.',
            'specs_json': json.dumps({'anc': 'Adaptive', 'spatial_audio': 'Yes', 'battery': '6 hours'}),
            'is_hot': 1
        },
        {
            'name': 'Garmin Forerunner 965',
            'category': 'رياضة ولياقة',
            'original_price': 2500,
            'deal_price': 1999,
            'image': '⌚',
            'description': 'ساعة رياضية احترافية مع GPS متقدم وتحليل الأداء.',
            'specs_json': json.dumps({'gps': 'Multi-band', 'display': 'AMOLED', 'battery': '23 days'}),
            'is_hot': 0
        },
        
        # Car Accessories (إكسسوارات السيارات)
        {
            'name': 'Xiaomi 70mai Dash Cam',
            'category': 'إكسسوارات السيارات',
            'original_price': 350,
            'deal_price': 250,
            'image': '📹',
            'description': 'كاميرا سيارة 4K مع رؤية ليلية متقدمة. تسجيل واضح على مدار الساعة.',
            'specs_json': json.dumps({'resolution': '4K', 'night_vision': 'Yes', 'storage': 'Up to 128GB'}),
            'is_hot': 0
        },
        {
            'name': 'Car Air Purifier',
            'category': 'إكسسوارات السيارات',
            'original_price': 280,
            'deal_price': 199,
            'image': '💨',
            'description': 'منقي هواء السيارة مع فلتر HEPA. هواء نقي ونظيف دائماً.',
            'specs_json': json.dumps({'filter': 'HEPA', 'coverage': '20 sqm', 'noise': '< 30dB'}),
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
    """Seed 20+ campaigns with varied engagement"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Check if already seeded
    c.execute('SELECT COUNT(*) FROM campaigns')
    if c.fetchone()[0] > 0:
        print("⏭️  Campaigns already seeded, skipping...")
        conn.close()
        return
    
    now = datetime.now()
    
    # Campaign configurations: (product_id, target, hours_until_deadline, current_participants)
    campaigns = [
        # Hot deals - high engagement, ending soon
        (1, 50, 6, 42),      # MacBook Air - 84%
        (2, 40, 12, 35),     # Apple Watch - 87%
        (6, 60, 18, 48),     # iPhone 15 Pro - 80%
        (7, 45, 24, 38),     # Galaxy S24 - 84%
        (11, 35, 8, 31),     # PS5 - 89%
        (17, 30, 4, 27),     # LG TV - 90%
        (21, 40, 10, 34),    # Dyson Airwrap - 85%
        (25, 50, 16, 43),    # Theragun - 86%
        (26, 55, 20, 45),    # AirPods Pro - 82%
        
        # Active deals - moderate engagement
        (3, 40, 48, 22),     # iPad Pro
        (4, 30, 72, 15),     # Sony XM5
        (5, 35, 96, 18),     # Galaxy Tab
        (8, 45, 120, 25),    # Pixel 8
        (9, 50, 144, 28),    # OnePlus 12
        (10, 40, 168, 20),   # Xiaomi 14
        (12, 35, 72, 18),    # Xbox
        (13, 30, 96, 14),    # Switch
        (14, 60, 120, 30),   # Gaming Chair
        (16, 40, 144, 22),   # Dyson V15
        (18, 35, 168, 16),   # Nespresso
        
        # New deals - low engagement
        (19, 50, 240, 12),   # Samsung Washer
        (20, 45, 280, 8),    # Air Fryer
        (22, 30, 320, 5),    # La Mer
        (23, 40, 360, 10),   # Braun
        (24, 35, 400, 7),    # Foreo
        (27, 45, 440, 15),   # Garmin
        (28, 60, 480, 18),   # Dash Cam
        (29, 50, 520, 12),   # Air Purifier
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
    """Seed FAQs for support page"""
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    
    # Check if already seeded
    c.execute('SELECT COUNT(*) FROM faqs')
    if c.fetchone()[0] > 0:
        print("⏭️  FAQs already seeded, skipping...")
        conn.close()
        return
    
    faqs = [
        # Payments
        {
            'category': 'payments',
            'q_ar': 'ما هي طرق الدفع المتاحة؟',
            'a_ar': 'نقبل الدفع عبر سداد، البطاقات البنكية (فيزا/ماستركارد)، والدفع نقداً عند الاستلام. جميع المعاملات مؤمنة بتشفير SSL.',
            'q_en': 'What payment methods are available?',
            'a_en': 'We accept SADAD, bank cards (Visa/Mastercard), and cash on delivery. All transactions are secured with SSL encryption.'
        },
        {
            'category': 'payments',
            'q_ar': 'هل الدفع آمن؟',
            'a_ar': 'نعم، جميع المعاملات المالية محمية بتشفير SSL 256-bit ونستخدم بوابات دفع معتمدة ومرخصة.',
            'q_en': 'Is payment secure?',
            'a_en': 'Yes, all financial transactions are protected with 256-bit SSL encryption and we use certified and licensed payment gateways.'
        },
        {
            'category': 'payments',
            'q_ar': 'متى يتم خصم المبلغ من حسابي؟',
            'a_ar': 'يتم خصم المبلغ فقط عند نجاح الصفقة واكتمال العدد المطلوب. إذا لم تنجح الصفقة، لن يتم خصم أي مبلغ.',
            'q_en': 'When will the amount be deducted from my account?',
            'a_en': 'The amount is only deducted when the deal succeeds and reaches the required number. If the deal fails, no amount will be deducted.'
        },
        
        # Joining
        {
            'category': 'joining',
            'q_ar': 'كيف أنضم لصفقة؟',
            'a_ar': 'اختر الصفقة التي تريدها، اضغط على "انضم الآن"، وأكمل التسجيل. ستنضم تلقائياً للصفقة وتحصل على السعر المخفض عند اكتمال العدد.',
            'q_en': 'How do I join a deal?',
            'a_en': 'Choose the deal you want, click "Join Now", and complete registration. You will automatically join the deal and get the discounted price when the target is reached.'
        },
        {
            'category': 'joining',
            'q_ar': 'هل يمكنني الانضمام لأكثر من صفقة؟',
            'a_ar': 'نعم! يمكنك الانضمام لصفقات متعددة مختلفة في نفس الوقت. لكن لا يمكنك الانضمام لنفس الصفقة أكثر من مرة.',
            'q_en': 'Can I join more than one deal?',
            'a_en': 'Yes! You can join multiple different deals at the same time. However, you cannot join the same deal more than once.'
        },
        {
            'category': 'joining',
            'q_ar': 'ماذا يحدث إذا لم يكتمل العدد؟',
            'a_ar': 'إذا لم يكتمل العدد المطلوب قبل انتهاء المهلة، تُلغى الصفقة تلقائياً ويُرجع أي مبلغ تم دفعه خلال 3-5 أيام عمل.',
            'q_en': 'What happens if the target is not reached?',
            'a_en': 'If the required number is not reached before the deadline, the deal is automatically cancelled and any paid amount is refunded within 3-5 business days.'
        },
        
        # Refunds
        {
            'category': 'refunds',
            'q_ar': 'كيف أطلب استرجاع؟',
            'a_ar': 'يمكنك طلب الاسترجاع خلال 14 يوم من استلام المنتج بشرط أن يكون بحالته الأصلية. تواصل معنا عبر الدعم الفني.',
            'q_en': 'How do I request a refund?',
            'a_en': 'You can request a refund within 14 days of receiving the product, provided it is in its original condition. Contact us through technical support.'
        },
        {
            'category': 'refunds',
            'q_ar': 'متى أسترد أموالي؟',
            'a_ar': 'يتم معالجة طلبات الاسترجاع خلال 3-5 أيام عمل وتُرجع الأموال بنفس طريقة الدفع الأصلية.',
            'q_en': 'When will I get my refund?',
            'a_en': 'Refund requests are processed within 3-5 business days and money is returned via the original payment method.'
        },
        
        # Delivery
        {
            'category': 'delivery',
            'q_ar': 'كم تستغرق عملية التوصيل؟',
            'a_ar': 'بعد نجاح الصفقة، يتم شحن المنتجات خلال 3-7 أيام عمل حسب موقعك. نوفر التوصيل لجميع مناطق ليبيا.',
            'q_en': 'How long does delivery take?',
            'a_en': 'After a successful deal, products are shipped within 3-7 business days depending on your location. We deliver to all areas of Libya.'
        },
        {
            'category': 'delivery',
            'q_ar': 'هل يمكنني تتبع شحنتي؟',
            'a_ar': 'نعم، سنرسل لك رقم التتبع عبر SMS والبريد الإلكتروني فور شحن طلبك.',
            'q_en': 'Can I track my shipment?',
            'a_en': 'Yes, we will send you the tracking number via SMS and email as soon as your order is shipped.'
        },
        
        # Account
        {
            'category': 'account',
            'q_ar': 'كيف أغير كلمة المرور؟',
            'a_ar': 'يمكنك تغيير كلمة المرور من صفحة حسابي > الإعدادات > تغيير كلمة المرور.',
            'q_en': 'How do I change my password?',
            'a_en': 'You can change your password from My Account > Settings > Change Password.'
        },
        {
            'category': 'account',
            'q_ar': 'نسيت كلمة المرور، ماذا أفعل؟',
            'a_ar': 'اضغط على "نسيت كلمة المرور" في صفحة تسجيل الدخول وأدخل بريدك الإلكتروني. سنرسل لك رابط إعادة تعيين كلمة المرور.',
            'q_en': 'I forgot my password, what should I do?',
            'a_en': 'Click "Forgot Password" on the login page and enter your email. We will send you a password reset link.'
        },
        
        # Security
        {
            'category': 'security',
            'q_ar': 'كيف تحمون بياناتي الشخصية؟',
            'a_ar': 'نستخدم تشفير SSL لجميع الاتصالات، ولا نشارك بياناتك مع أي طرف ثالث. بياناتك محمية وفق أعلى معايير الأمان.',
            'q_en': 'How do you protect my personal data?',
            'a_en': 'We use SSL encryption for all communications and do not share your data with any third party. Your data is protected according to the highest security standards.'
        },
        {
            'category': 'security',
            'q_ar': 'هل المنتجات أصلية ومضمونة؟',
            'a_ar': 'نعم، جميع منتجاتنا أصلية 100% ومستوردة من الوكلاء الرسميين مع ضمان المصنع الكامل.',
            'q_en': 'Are the products original and guaranteed?',
            'a_en': 'Yes, all our products are 100% original and imported from official distributors with full manufacturer warranty.'
        },
        
        # Contact
        {
            'category': 'contact',
            'q_ar': 'كيف أتواصل معكم؟',
            'a_ar': 'يمكنك التواصل معنا عبر: البريد الإلكتروني support@safqa.ly، الهاتف 0912345678، أو عبر نموذج الدعم في الموقع.',
            'q_en': 'How can I contact you?',
            'a_en': 'You can contact us via: Email support@safqa.ly, Phone 0912345678, or through the support form on the website.'
        },
        {
            'category': 'contact',
            'q_ar': 'ما هي ساعات العمل؟',
            'a_ar': 'فريق الدعم متاح من السبت إلى الخميس، من 9 صباحاً حتى 9 مساءً. نرد على الاستفسارات خلال 24 ساعة.',
            'q_en': 'What are your working hours?',
            'a_en': 'Our support team is available Saturday to Thursday, 9 AM to 9 PM. We respond to inquiries within 24 hours.'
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
    print("\n" + "="*60)
    print("🚀 SAFQA Database Initialization")
    print("="*60 + "\n")
    
    init_db()
    seed_products()
    seed_campaigns()
    seed_faqs()
    
    print("\n" + "="*60)
    print("✅ Database seeding complete!")
    print("="*60 + "\n")

if __name__ == '__main__':
    main()
