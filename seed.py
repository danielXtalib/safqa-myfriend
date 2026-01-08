"""
SAFQA Database Seeding Script
Creates database tables and seeds with 25+ products, 20+ campaigns
Idempotent - safe to run multiple times
"""

import sqlite3
import json
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
import random
import os

DATABASE = os.environ.get("SAFQA_DB_PATH", "safqa.db")

def create_tables(conn):
    """Create all database tables."""
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_admin INTEGER DEFAULT 0,
            is_blocked INTEGER DEFAULT 0,
            blocked_reason TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Notifications table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            message TEXT NOT NULL,
            type TEXT DEFAULT 'info',
            is_read INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Products table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            original_price REAL NOT NULL,
            deal_price REAL NOT NULL,
            image TEXT,
            description TEXT,
            specs_json TEXT,
            is_hot INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Campaigns table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS campaigns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            target INTEGER NOT NULL,
            current INTEGER DEFAULT 0,
            deadline TIMESTAMP NOT NULL,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    ''')
    
    # Participants table with UNIQUE constraint
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS participants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            campaign_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            user_phone TEXT NOT NULL,
            participant_status TEXT DEFAULT 'joined',
            joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (campaign_id) REFERENCES campaigns(id),
            FOREIGN KEY (user_id) REFERENCES users(id),
            UNIQUE(campaign_id, user_id)
        )
    ''')
    
    # Support tickets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS support_tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            subject TEXT NOT NULL,
            category TEXT NOT NULL,
            message TEXT NOT NULL,
            status TEXT DEFAULT 'open',
            admin_reply TEXT,
            replied_at TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # FAQs table
    cursor.execute('''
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
    print("[OK] Tables created successfully")

def seed_products(conn):
    """Seed 25+ products."""
    cursor = conn.cursor()
    
    # Check if products exist
    cursor.execute('SELECT COUNT(*) FROM products')
    if cursor.fetchone()[0] > 0:
        print("[OK] Products already seeded")
        return
    
    products = [
        # Electronics (8 products)
        {
            "name": "آيفون 15 برو ماكس",
            "category": "إلكترونيات",
            "original_price": 6500,
            "deal_price": 5200,
            "image": "iphone15.jpg",
            "description": "أحدث إصدار من آبل مع كاميرا احترافية وشريحة A17 Pro",
            "specs": {"الشاشة": "6.7 بوصة", "التخزين": "256 جيجا", "الكاميرا": "48 ميجابكسل", "البطارية": "4422 mAh"},
            "is_hot": 1
        },
        {
            "name": "سامسونج جالكسي S24 ألترا",
            "category": "إلكترونيات",
            "original_price": 5800,
            "deal_price": 4500,
            "image": "samsung_s24.jpg",
            "description": "هاتف سامسونج الرائد مع قلم S Pen وذكاء اصطناعي متقدم",
            "specs": {"الشاشة": "6.8 بوصة", "التخزين": "256 جيجا", "الكاميرا": "200 ميجابكسل", "RAM": "12 جيجا"},
            "is_hot": 1
        },
        {
            "name": "لابتوب ماك بوك برو 14",
            "category": "إلكترونيات",
            "original_price": 12000,
            "deal_price": 9800,
            "image": "macbook_pro.jpg",
            "description": "ماك بوك برو مع شريحة M3 Pro للمحترفين",
            "specs": {"المعالج": "M3 Pro", "RAM": "18 جيجا", "التخزين": "512 SSD", "الشاشة": "14.2 بوصة Liquid Retina XDR"},
            "is_hot": 1
        },
        {
            "name": "سماعات AirPods Pro 2",
            "category": "إلكترونيات",
            "original_price": 1200,
            "deal_price": 890,
            "image": "airpods_pro.jpg",
            "description": "سماعات لاسلكية مع إلغاء الضوضاء النشط",
            "specs": {"إلغاء الضوضاء": "نعم", "البطارية": "6 ساعات", "الشحن": "MagSafe", "مقاومة الماء": "IPX4"},
            "is_hot": 0
        },
        {
            "name": "تلفزيون سامسونج 65 بوصة QLED",
            "category": "إلكترونيات",
            "original_price": 8500,
            "deal_price": 6200,
            "image": "samsung_tv.jpg",
            "description": "تلفزيون ذكي بدقة 4K وتقنية QLED",
            "specs": {"الحجم": "65 بوصة", "الدقة": "4K UHD", "التقنية": "QLED", "النظام": "Tizen"},
            "is_hot": 1
        },
        {
            "name": "بلايستيشن 5 ديجيتال",
            "category": "إلكترونيات",
            "original_price": 2800,
            "deal_price": 2200,
            "image": "ps5.jpg",
            "description": "أحدث جهاز ألعاب من سوني مع تجربة لعب فائقة",
            "specs": {"التخزين": "825 جيجا SSD", "الدقة": "4K 120fps", "يد التحكم": "DualSense", "الصوت": "3D Audio"},
            "is_hot": 1
        },
        {
            "name": "كاميرا كانون EOS R6",
            "category": "إلكترونيات",
            "original_price": 11000,
            "deal_price": 8500,
            "image": "canon_r6.jpg",
            "description": "كاميرا احترافية بدون مرآة للمصورين المحترفين",
            "specs": {"المستشعر": "20.1 MP Full Frame", "الفيديو": "4K 60fps", "التثبيت": "IBIS 8 stops", "ISO": "100-102400"},
            "is_hot": 0
        },
        {
            "name": "ساعة أبل ألترا 2",
            "category": "إلكترونيات",
            "original_price": 3800,
            "deal_price": 3200,
            "image": "apple_watch_ultra.jpg",
            "description": "ساعة ذكية للرياضيين والمغامرين",
            "specs": {"الشاشة": "49mm", "البطارية": "36 ساعة", "مقاومة الماء": "100 متر", "GPS": "دقة عالية"},
            "is_hot": 0
        },
        
        # Home Appliances (6 products)
        {
            "name": "مكيف سبليت إل جي 18000 وحدة",
            "category": "أجهزة منزلية",
            "original_price": 4500,
            "deal_price": 3400,
            "image": "lg_ac.jpg",
            "description": "مكيف هواء موفر للطاقة مع تقنية التبريد السريع",
            "specs": {"القدرة": "18000 BTU", "كفاءة الطاقة": "A++", "التحكم": "واي فاي", "الضوضاء": "19 ديسيبل"},
            "is_hot": 1
        },
        {
            "name": "غسالة سامسونج 10 كيلو",
            "category": "أجهزة منزلية",
            "original_price": 3200,
            "deal_price": 2400,
            "image": "samsung_washer.jpg",
            "description": "غسالة أوتوماتيكية بتقنية البخار للتنظيف العميق",
            "specs": {"السعة": "10 كيلو", "السرعة": "1400 دورة", "التقنية": "EcoBubble", "كفاءة الطاقة": "A+++"},
            "is_hot": 0
        },
        {
            "name": "ثلاجة هيتاشي 650 لتر",
            "category": "أجهزة منزلية",
            "original_price": 7500,
            "deal_price": 5800,
            "image": "hitachi_fridge.jpg",
            "description": "ثلاجة عائلية كبيرة مع تقنية التبريد المتعدد",
            "specs": {"السعة": "650 لتر", "الأبواب": "French Door", "التقنية": "Inverter", "لون": "فضي"},
            "is_hot": 1
        },
        {
            "name": "مكنسة دايسون V15",
            "category": "أجهزة منزلية",
            "original_price": 3500,
            "deal_price": 2700,
            "image": "dyson_v15.jpg",
            "description": "مكنسة لاسلكية مع ليزر لكشف الغبار",
            "specs": {"القوة": "230 واط", "البطارية": "60 دقيقة", "السعة": "0.76 لتر", "الوزن": "2.6 كيلو"},
            "is_hot": 0
        },
        {
            "name": "فرن كهربائي بوش 60 سم",
            "category": "أجهزة منزلية",
            "original_price": 4200,
            "deal_price": 3300,
            "image": "bosch_oven.jpg",
            "description": "فرن مدمج مع تنظيف ذاتي وشاشة لمس",
            "specs": {"السعة": "71 لتر", "البرامج": "13 برنامج", "التنظيف": "Pyrolytic", "التحكم": "شاشة لمس"},
            "is_hot": 0
        },
        {
            "name": "خلاط كيتشن إيد احترافي",
            "category": "أجهزة منزلية",
            "original_price": 2800,
            "deal_price": 2100,
            "image": "kitchenaid.jpg",
            "description": "خلاط احترافي للمطبخ مع ملحقات متعددة",
            "specs": {"القوة": "325 واط", "السعة": "4.8 لتر", "السرعات": "10 سرعات", "الملحقات": "3 ملحقات"},
            "is_hot": 0
        },
        
        # Furniture (5 products)
        {
            "name": "أريكة جلد إيطالي 3 مقاعد",
            "category": "أثاث",
            "original_price": 8500,
            "deal_price": 6200,
            "image": "italian_sofa.jpg",
            "description": "أريكة فاخرة من الجلد الإيطالي الطبيعي",
            "specs": {"المادة": "جلد طبيعي", "الأبعاد": "220×90×85 سم", "اللون": "بني داكن", "الضمان": "5 سنوات"},
            "is_hot": 1
        },
        {
            "name": "طاولة طعام خشب بلوط",
            "category": "أثاث",
            "original_price": 5500,
            "deal_price": 4200,
            "image": "oak_table.jpg",
            "description": "طاولة طعام من خشب البلوط الصلب مع 6 كراسي",
            "specs": {"المادة": "خشب بلوط", "الأبعاد": "180×90×75 سم", "الكراسي": "6 كراسي", "التشطيب": "طبيعي"},
            "is_hot": 0
        },
        {
            "name": "سرير بوكس سبرينغ ملكي",
            "category": "أثاث",
            "original_price": 6000,
            "deal_price": 4500,
            "image": "king_bed.jpg",
            "description": "سرير ملكي مريح مع مرتبة طبية",
            "specs": {"الحجم": "King Size 200×200", "المرتبة": "طبية Ortho", "الارتفاع": "60 سم", "الضمان": "10 سنوات"},
            "is_hot": 0
        },
        {
            "name": "مكتب خشب مع خزانة",
            "category": "أثاث",
            "original_price": 3200,
            "deal_price": 2400,
            "image": "office_desk.jpg",
            "description": "مكتب عمل عصري مع أدراج وخزانة",
            "specs": {"المادة": "MDF مطلي", "الأبعاد": "160×70×75 سم", "الأدراج": "4 أدراج", "اللون": "أبيض/خشبي"},
            "is_hot": 0
        },
        {
            "name": "خزانة ملابس 6 أبواب",
            "category": "أثاث",
            "original_price": 4800,
            "deal_price": 3600,
            "image": "wardrobe.jpg",
            "description": "خزانة ملابس كبيرة مع مرآة ورفوف متعددة",
            "specs": {"الأبواب": "6 أبواب", "الأبعاد": "300×60×220 سم", "المرآة": "نعم", "الأدراج": "8 أدراج"},
            "is_hot": 0
        },
        
        # Sports & Fitness (4 products)
        {
            "name": "جهاز مشي كهربائي احترافي",
            "category": "رياضة",
            "original_price": 5500,
            "deal_price": 4200,
            "image": "treadmill.jpg",
            "description": "جهاز مشي وجري مع شاشة تفاعلية وبرامج متنوعة",
            "specs": {"السرعة": "0-20 كم/س", "الميل": "0-15%", "الشاشة": "10 بوصة", "الوزن المحمول": "150 كيلو"},
            "is_hot": 1
        },
        {
            "name": "دراجة تمارين ذكية",
            "category": "رياضة",
            "original_price": 3800,
            "deal_price": 2900,
            "image": "smart_bike.jpg",
            "description": "دراجة تمارين مع اتصال بالتطبيقات الرياضية",
            "specs": {"المقاومة": "32 مستوى", "الشاشة": "HD 22 بوصة", "الاتصال": "Bluetooth/WiFi", "البرامج": "100+ برنامج"},
            "is_hot": 0
        },
        {
            "name": "مجموعة أثقال قابلة للتعديل",
            "category": "رياضة",
            "original_price": 1800,
            "deal_price": 1350,
            "image": "dumbbells.jpg",
            "description": "مجموعة أثقال من 2.5 إلى 25 كيلو",
            "specs": {"الوزن": "2.5-25 كيلو", "القطع": "زوج واحد", "المادة": "حديد مطلي", "التخزين": "حامل مضمن"},
            "is_hot": 0
        },
        {
            "name": "بساط يوغا احترافي",
            "category": "رياضة",
            "original_price": 350,
            "deal_price": 220,
            "image": "yoga_mat.jpg",
            "description": "بساط يوغا سميك مضاد للانزلاق",
            "specs": {"السماكة": "8 مم", "الأبعاد": "183×68 سم", "المادة": "TPE صديق للبيئة", "الوزن": "1.2 كيلو"},
            "is_hot": 0
        },
        
        # Fashion & Accessories (4 products)
        {
            "name": "حقيبة يد مايكل كورس",
            "category": "أزياء",
            "original_price": 1800,
            "deal_price": 1200,
            "image": "mk_bag.jpg",
            "description": "حقيبة يد نسائية أنيقة من الجلد الطبيعي",
            "specs": {"المادة": "جلد طبيعي", "الأبعاد": "32×25×12 سم", "الإغلاق": "سحاب", "الجيوب": "4 جيوب داخلية"},
            "is_hot": 0
        },
        {
            "name": "نظارة شمسية راي بان أفياتور",
            "category": "أزياء",
            "original_price": 850,
            "deal_price": 580,
            "image": "rayban.jpg",
            "description": "نظارة شمسية كلاسيكية بإطار ذهبي",
            "specs": {"الإطار": "معدن ذهبي", "العدسات": "زجاج G-15", "الحماية": "UV 100%", "الحجم": "58 مم"},
            "is_hot": 1
        },
        {
            "name": "ساعة رولكس ديت جست",
            "category": "أزياء",
            "original_price": 45000,
            "deal_price": 38000,
            "image": "rolex.jpg",
            "description": "ساعة فاخرة سويسرية الصنع",
            "specs": {"الحركة": "أوتوماتيك", "المادة": "ستانلس ستيل", "مقاومة الماء": "100 متر", "الضمان": "5 سنوات"},
            "is_hot": 1
        },
        {
            "name": "حذاء نايك اير ماكس",
            "category": "أزياء",
            "original_price": 750,
            "deal_price": 520,
            "image": "nike_air.jpg",
            "description": "حذاء رياضي مريح للاستخدام اليومي",
            "specs": {"المادة": "نسيج وجلد صناعي", "النعل": "Air Max", "الإغلاق": "أربطة", "المقاسات": "40-46"},
            "is_hot": 0
        },
    ]
    
    for p in products:
        cursor.execute('''
            INSERT INTO products (name, category, original_price, deal_price, image, description, specs_json, is_hot)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            p['name'], p['category'], p['original_price'], p['deal_price'],
            p['image'], p['description'], json.dumps(p['specs'], ensure_ascii=False), p['is_hot']
        ))
    
    conn.commit()
    print(f"[OK] Seeded {len(products)} products")

def seed_campaigns(conn):
    """Seed 20+ campaigns."""
    cursor = conn.cursor()
    
    # Check if campaigns exist
    cursor.execute('SELECT COUNT(*) FROM campaigns')
    if cursor.fetchone()[0] > 0:
        print("[OK] Campaigns already seeded")
        return
    
    # Get all products
    cursor.execute('SELECT id, is_hot FROM products')
    products = cursor.fetchall()
    
    campaigns_data = []
    now = datetime.now()
    
    for i, product in enumerate(products):
        product_id = product[0]
        is_hot = product[1]
        
        # Vary targets and current participants
        if is_hot:
            target = random.choice([50, 75, 100, 150])
            current = random.randint(int(target * 0.4), int(target * 0.85))
        else:
            target = random.choice([30, 50, 75])
            current = random.randint(int(target * 0.2), int(target * 0.6))
        
        # Vary deadlines (1 to 14 days from now)
        days_until = random.randint(1, 14)
        hours_until = random.randint(0, 23)
        deadline = now + timedelta(days=days_until, hours=hours_until)
        
        campaigns_data.append({
            'product_id': product_id,
            'target': target,
            'current': current,
            'deadline': deadline,
            'status': 'active'
        })
    
    for c in campaigns_data:
        cursor.execute('''
            INSERT INTO campaigns (product_id, target, current, deadline, status, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (c['product_id'], c['target'], c['current'], c['deadline'], c['status'], now))
    
    conn.commit()
    print(f"[OK] Seeded {len(campaigns_data)} campaigns")

def seed_faqs(conn):
    """Seed FAQs."""
    cursor = conn.cursor()
    
    # Check if FAQs exist
    cursor.execute('SELECT COUNT(*) FROM faqs')
    if cursor.fetchone()[0] > 0:
        print("[OK] FAQs already seeded")
        return
    
    faqs = [
        # Payments
        {
            "category": "payments",
            "q_ar": "ما هي طرق الدفع المتاحة؟",
            "a_ar": "نوفر عدة طرق للدفع: الدفع عند الاستلام، بطاقات الائتمان، وخدمة صدد الإلكترونية. جميع المعاملات آمنة ومشفرة.",
            "q_en": "What payment methods are available?",
            "a_en": "We offer multiple payment methods: Cash on Delivery, Credit Cards, and Sadad electronic payment. All transactions are secure and encrypted."
        },
        {
            "category": "payments",
            "q_ar": "هل يمكنني الدفع بالتقسيط؟",
            "a_ar": "حالياً نوفر خيار الدفع الكامل فقط. نعمل على إضافة خيارات التقسيط قريباً.",
            "q_en": "Can I pay in installments?",
            "a_en": "Currently we only offer full payment. We are working on adding installment options soon."
        },
        
        # Joining
        {
            "category": "joining",
            "q_ar": "كيف يمكنني الانضمام لصفقة؟",
            "a_ar": "1. اختر المنتج الذي تريده\n2. اضغط على 'انضم للصفقة'\n3. سجل دخولك أو أنشئ حساب جديد\n4. أكد انضمامك وانتظر اكتمال العدد",
            "q_en": "How can I join a deal?",
            "a_en": "1. Choose the product you want\n2. Click 'Join Deal'\n3. Login or create a new account\n4. Confirm your participation and wait for the target to be reached"
        },
        {
            "category": "joining",
            "q_ar": "هل يمكنني الانضمام لنفس الصفقة مرتين؟",
            "a_ar": "لا، كل مستخدم يمكنه الانضمام لنفس الصفقة مرة واحدة فقط لضمان العدالة لجميع المشاركين.",
            "q_en": "Can I join the same deal twice?",
            "a_en": "No, each user can only join the same deal once to ensure fairness for all participants."
        },
        {
            "category": "joining",
            "q_ar": "ماذا يحدث إذا لم يكتمل العدد المطلوب؟",
            "a_ar": "إذا انتهت المهلة ولم يكتمل العدد، تُلغى الصفقة تلقائياً ولن يُخصم أي مبلغ من المشاركين.",
            "q_en": "What happens if the target is not reached?",
            "a_en": "If the deadline passes and the target is not reached, the deal is automatically cancelled and no charges will be made."
        },
        
        # Refunds
        {
            "category": "refunds",
            "q_ar": "ما هي سياسة الاسترجاع؟",
            "a_ar": "يمكنك طلب استرجاع خلال 14 يوم من استلام المنتج بشرط أن يكون في حالته الأصلية مع جميع الملحقات.",
            "q_en": "What is the refund policy?",
            "a_en": "You can request a refund within 14 days of receiving the product, provided it's in its original condition with all accessories."
        },
        {
            "category": "refunds",
            "q_ar": "كم يستغرق استرداد المبلغ؟",
            "a_ar": "بعد الموافقة على طلب الاسترجاع، يتم استرداد المبلغ خلال 5-7 أيام عمل حسب طريقة الدفع الأصلية.",
            "q_en": "How long does a refund take?",
            "a_en": "After approval, refunds are processed within 5-7 business days depending on the original payment method."
        },
        
        # Delivery
        {
            "category": "delivery",
            "q_ar": "ما هي مناطق التوصيل؟",
            "a_ar": "نوصل لجميع مناطق ليبيا: طرابلس، بنغازي، مصراتة، سبها، والمدن الأخرى. قد تختلف مدة التوصيل حسب المنطقة.",
            "q_en": "What areas do you deliver to?",
            "a_en": "We deliver to all areas of Libya: Tripoli, Benghazi, Misrata, Sabha, and other cities. Delivery time may vary by region."
        },
        {
            "category": "delivery",
            "q_ar": "كم تستغرق عملية التوصيل؟",
            "a_ar": "طرابلس وبنغازي: 2-4 أيام\nمصراتة وسبها: 4-6 أيام\nالمناطق الأخرى: 5-8 أيام",
            "q_en": "How long does delivery take?",
            "a_en": "Tripoli and Benghazi: 2-4 days\nMisrata and Sabha: 4-6 days\nOther areas: 5-8 days"
        },
        {
            "category": "delivery",
            "q_ar": "هل رسوم التوصيل مجانية؟",
            "a_ar": "نعم! التوصيل مجاني لجميع الصفقات الناجحة داخل ليبيا.",
            "q_en": "Is delivery free?",
            "a_en": "Yes! Delivery is free for all successful deals within Libya."
        },
        
        # Account
        {
            "category": "account",
            "q_ar": "كيف أغير كلمة المرور؟",
            "a_ar": "اذهب إلى إعدادات الحساب > الأمان > تغيير كلمة المرور. أدخل كلمة المرور الحالية ثم الجديدة.",
            "q_en": "How do I change my password?",
            "a_en": "Go to Account Settings > Security > Change Password. Enter your current password and then the new one."
        },
        {
            "category": "account",
            "q_ar": "كيف أحذف حسابي؟",
            "a_ar": "تواصل مع الدعم الفني من خلال صفحة الدعم أو أرسل طلباً عبر البريد الإلكتروني. سنقوم بمعالجة طلبك خلال 48 ساعة.",
            "q_en": "How do I delete my account?",
            "a_en": "Contact support through the support page or send a request via email. We will process your request within 48 hours."
        },
        
        # Security
        {
            "category": "security",
            "q_ar": "هل بياناتي آمنة؟",
            "a_ar": "نعم، نستخدم أعلى معايير الأمان لحماية بياناتك. جميع المعاملات مشفرة ولا نشارك بياناتك مع أي طرف ثالث.",
            "q_en": "Is my data secure?",
            "a_en": "Yes, we use the highest security standards to protect your data. All transactions are encrypted and we never share your data with third parties."
        },
        {
            "category": "security",
            "q_ar": "ماذا أفعل إذا شككت بنشاط مريب في حسابي؟",
            "a_ar": "غيّر كلمة المرور فوراً وتواصل مع الدعم الفني. سنراجع نشاط حسابك ونتخذ الإجراءات اللازمة.",
            "q_en": "What do I do if I suspect suspicious activity on my account?",
            "a_en": "Change your password immediately and contact support. We will review your account activity and take necessary actions."
        },
        
        # Contact
        {
            "category": "contact",
            "q_ar": "كيف أتواصل مع خدمة العملاء؟",
            "a_ar": "يمكنك التواصل معنا عبر:\n- الدردشة المباشرة (24/7)\n- البريد: support@safqa.ly\n- الهاتف: 091-123-4567",
            "q_en": "How do I contact customer service?",
            "a_en": "You can reach us via:\n- Live chat (24/7)\n- Email: support@safqa.ly\n- Phone: 091-123-4567"
        },
        {
            "category": "contact",
            "q_ar": "ما هي ساعات العمل؟",
            "a_ar": "الدردشة المباشرة متاحة 24 ساعة. الدعم الهاتفي من 9 صباحاً إلى 9 مساءً (السبت - الخميس).",
            "q_en": "What are your working hours?",
            "a_en": "Live chat is available 24/7. Phone support is from 9 AM to 9 PM (Saturday - Thursday)."
        },
    ]
    
    for faq in faqs:
        cursor.execute('''
            INSERT INTO faqs (category, q_ar, a_ar, q_en, a_en)
            VALUES (?, ?, ?, ?, ?)
        ''', (faq['category'], faq['q_ar'], faq['a_ar'], faq['q_en'], faq['a_en']))
    
    conn.commit()
    print(f"[OK] Seeded {len(faqs)} FAQs")

def seed_demo_user(conn):
    """Seed a demo user for testing."""
    cursor = conn.cursor()
    
    # Check if demo user exists
    cursor.execute('SELECT id FROM users WHERE email = ?', ('demo@safqa.ly',))
    if cursor.fetchone():
        print("[OK] Demo user already exists")
        return
    
    password_hash = generate_password_hash('Demo1234')
    cursor.execute('''
        INSERT INTO users (first_name, last_name, email, phone, password_hash, is_admin, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('مستخدم', 'تجريبي', 'demo@safqa.ly', '0912345678', password_hash, 0, datetime.now()))
    
    conn.commit()
    print("[OK] Created demo user (demo@safqa.ly / Demo1234)")

def seed_admin_user(conn):
    """Seed the admin user (Adam Tale)."""
    cursor = conn.cursor()
    
    # Check if admin user exists
    cursor.execute('SELECT id FROM users WHERE email = ?', ('admin@safqa.ly',))
    if cursor.fetchone():
        print("[OK] Admin user already exists")
        return
    
    # Adam's admin account
    password_hash = generate_password_hash('Admin@2026')
    cursor.execute('''
        INSERT INTO users (first_name, last_name, email, phone, password_hash, is_admin, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ('Adam', 'Tale', 'admin@safqa.ly', '0919981147', password_hash, 1, datetime.now()))
    
    conn.commit()
    print("[OK] Created admin user (admin@safqa.ly / Admin@2026)")

def main():
    """Main seeding function."""
    print("\n" + "="*50)
    print("SAFQA Database Seeding")
    print("="*50 + "\n")
    
    # Ensure DB directory exists (useful when SAFQA_DB_PATH points to a mounted disk folder)
    db_dir = os.path.dirname(os.path.abspath(DATABASE))
    if db_dir and not os.path.exists(db_dir):
        os.makedirs(db_dir, exist_ok=True)

    conn = sqlite3.connect(DATABASE)
    
    try:
        create_tables(conn)
        seed_products(conn)
        seed_campaigns(conn)
        seed_faqs(conn)
        seed_demo_user(conn)
        seed_admin_user(conn)
        
        print("\n" + "="*50)
        print("[OK] Database seeding completed successfully!")
        print("="*50)
        print("\nDemo credentials:")
        print("  Email: demo@safqa.ly")
        print("  Password: Demo1234")
        print("\nAdmin credentials:")
        print("  Email: admin@safqa.ly")
        print("  Password: Admin@2026")
        print("="*50 + "\n")
        
    except Exception as e:
        print(f"\n[ERROR] Error: {e}")
        raise
    finally:
        conn.close()

if __name__ == '__main__':
    main()
