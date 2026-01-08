"""
SAFQA (صفقة) - Group Buying Deals Platform
Flask Monolith Application
"""

import os
import sqlite3
import json
import threading
from datetime import datetime, timedelta
from functools import wraps
from flask import (
    Flask, render_template, request, redirect, url_for, 
    flash, session, jsonify, g
)
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev_only_change_me")
# For Render: set SAFQA_DB_PATH to a persistent disk path (e.g. /var/data/safqa.db)
app.config["DATABASE"] = os.environ.get("SAFQA_DB_PATH", "safqa.db")

# ============================================================
# ONLINE VISITORS TRACKING (in-memory, resets on restart)
# ============================================================
online_visitors = {}  # {visitor_id: {'last_seen': datetime, 'page': str, 'user_id': int|None}}
online_lock = threading.Lock()

# ============================================================
# DATABASE HELPERS
# ============================================================

def get_db():
    """Get database connection."""
    if 'db' not in g:
        g.db = sqlite3.connect(
            app.config['DATABASE'],
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    """Close database connection."""
    db = g.pop('db', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    """Query database and return results."""
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    """Execute database query."""
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    lastrowid = cur.lastrowid
    cur.close()
    return lastrowid

# ============================================================
# AUTH DECORATORS
# ============================================================

def login_required(f):
    """Decorator to require login."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return jsonify({'error': 'login_required', 'message': 'يجب تسجيل الدخول أولاً'}), 401
            flash('يجب تسجيل الدخول أولاً', 'warning')
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator to require admin login."""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('يجب تسجيل الدخول أولاً', 'warning')
            return redirect(url_for('login', next=request.url))
        user = query_db('SELECT is_admin FROM users WHERE id = ?', [session['user_id']], one=True)
        if not user or not user['is_admin']:
            flash('ليس لديك صلاحية الوصول', 'error')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

def get_current_user():
    """Get current logged in user."""
    if 'user_id' in session:
        return query_db('SELECT * FROM users WHERE id = ?', [session['user_id']], one=True)
    return None

# ============================================================
# NOTIFICATION HELPERS
# ============================================================

def send_notification(user_id, title, message, notif_type='info'):
    """Send a notification to a user."""
    execute_db('''
        INSERT INTO notifications (user_id, title, message, type, created_at)
        VALUES (?, ?, ?, ?, ?)
    ''', [user_id, title, message, notif_type, datetime.now()])

def get_user_notifications(user_id, limit=10, unread_only=False):
    """Get notifications for a user."""
    if unread_only:
        return query_db('''
            SELECT * FROM notifications 
            WHERE user_id = ? AND is_read = 0
            ORDER BY created_at DESC
            LIMIT ?
        ''', [user_id, limit])
    else:
        return query_db('''
            SELECT * FROM notifications 
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT ?
        ''', [user_id, limit])

def get_unread_notification_count(user_id):
    """Get count of unread notifications."""
    result = query_db('SELECT COUNT(*) as count FROM notifications WHERE user_id = ? AND is_read = 0', [user_id], one=True)
    return result['count'] if result else 0

# ============================================================
# CONTEXT PROCESSORS
# ============================================================

@app.context_processor
def inject_globals():
    """Inject global variables into templates."""
    user = get_current_user()
    
    # Get stats
    stats = {
        'total_users': query_db('SELECT COUNT(*) as count FROM users', one=True)['count'],
        'active_deals': query_db('SELECT COUNT(*) as count FROM campaigns WHERE status = "active"', one=True)['count'],
        'completed_deals': query_db('SELECT COUNT(*) as count FROM campaigns WHERE status = "success"', one=True)['count'],
        'total_savings': 847500  # Mock realistic savings in LYD
    }
    
    # Get categories
    categories = query_db('SELECT DISTINCT category FROM products ORDER BY category')
    
    # Get unread notification count for logged-in users
    unread_notifications = 0
    if user:
        unread_notifications = get_unread_notification_count(user['id'])
    
    return {
        'current_user': user,
        'stats': stats,
        'categories': [c['category'] for c in categories],
        'now': datetime.now(),
        'unread_notifications': unread_notifications
    }

# ============================================================
# VISITOR TRACKING
# ============================================================

@app.before_request
def track_visitor():
    """Track online visitors on each request."""
    # Skip static files and API endpoints
    if request.path.startswith('/static') or request.path.startswith('/api/'):
        return
    
    # Get or create visitor ID
    visitor_id = session.get('visitor_id')
    if not visitor_id:
        import uuid
        visitor_id = str(uuid.uuid4())[:8]
        session['visitor_id'] = visitor_id
    
    # Update visitor info
    with online_lock:
        online_visitors[visitor_id] = {
            'last_seen': datetime.now(),
            'page': request.path,
            'user_id': session.get('user_id'),
            'user_name': session.get('user_name')
        }
        
        # Clean up old visitors (inactive for more than 5 minutes)
        cutoff = datetime.now() - timedelta(minutes=5)
        expired = [k for k, v in online_visitors.items() if v['last_seen'] < cutoff]
        for k in expired:
            del online_visitors[k]

def get_online_count():
    """Get count of online visitors."""
    with online_lock:
        return len(online_visitors)

def get_online_visitors_list():
    """Get list of online visitors for admin."""
    with online_lock:
        result = []
        for vid, info in online_visitors.items():
            result.append({
                'visitor_id': vid,
                'page': info['page'],
                'user_id': info['user_id'],
                'user_name': info['user_name'],
                'last_seen': info['last_seen']
            })
        # Sort by last_seen descending
        result.sort(key=lambda x: x['last_seen'], reverse=True)
        return result

# ============================================================
# ROUTES - PAGES
# ============================================================

@app.route('/')
def index():
    """Home page."""
    # Get hot deals
    hot_deals = query_db('''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.status = "active" AND p.is_hot = 1
        ORDER BY c.deadline ASC 
        LIMIT 6
    ''')
    
    # Get all active deals
    all_deals = query_db('''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.status = "active"
        ORDER BY c.created_at DESC
        LIMIT 12
    ''')
    
    # Get categories with counts
    categories_with_counts = query_db('''
        SELECT p.category, COUNT(*) as count 
        FROM products p 
        JOIN campaigns c ON p.id = c.product_id 
        WHERE c.status = "active"
        GROUP BY p.category
    ''')
    
    return render_template('index.html', 
                          hot_deals=hot_deals, 
                          all_deals=all_deals,
                          categories_with_counts=categories_with_counts)

@app.route('/hot-deals')
def hot_deals():
    """Hot deals page."""
    deals = query_db('''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.status = "active" AND p.is_hot = 1
        ORDER BY discount DESC
    ''')
    
    return render_template('hot_deals.html', deals=deals)

@app.route('/categories')
def categories():
    """Categories page."""
    category = request.args.get('category', '')
    sort = request.args.get('sort', 'newest')
    search = request.args.get('search', '')
    
    # Build query
    query = '''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.status = "active"
    '''
    params = []
    
    if category:
        query += ' AND p.category = ?'
        params.append(category)
    
    if search:
        query += ' AND (p.name LIKE ? OR p.description LIKE ?)'
        params.extend([f'%{search}%', f'%{search}%'])
    
    # Sorting
    if sort == 'ending_soon':
        query += ' ORDER BY c.deadline ASC'
    elif sort == 'highest_discount':
        query += ' ORDER BY discount DESC'
    elif sort == 'most_joined':
        query += ' ORDER BY c.current DESC'
    else:  # newest
        query += ' ORDER BY c.created_at DESC'
    
    deals = query_db(query, params)
    
    # Get all categories
    all_categories = query_db('SELECT DISTINCT category FROM products ORDER BY category')
    
    return render_template('categories.html', 
                          deals=deals, 
                          all_categories=[c['category'] for c in all_categories],
                          current_category=category,
                          current_sort=sort,
                          search_query=search)

@app.route('/deal/<int:deal_id>')
def deal_detail(deal_id):
    """Deal detail page."""
    deal = query_db('''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.specs_json, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.id = ?
    ''', [deal_id], one=True)
    
    if not deal:
        flash('الصفقة غير موجودة', 'error')
        return redirect(url_for('index'))
    
    # Check if user already joined
    user_joined = False
    if 'user_id' in session:
        participant = query_db(
            'SELECT * FROM participants WHERE campaign_id = ? AND user_id = ?',
            [deal_id, session['user_id']], one=True
        )
        user_joined = participant is not None
    
    # Get related deals
    related_deals = query_db('''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.status = "active" AND c.id != ? AND p.category = ?
        ORDER BY RANDOM()
        LIMIT 4
    ''', [deal_id, deal['category']])
    
    # Parse specs
    specs = json.loads(deal['specs_json']) if deal['specs_json'] else {}
    
    return render_template('deal_detail.html', 
                          deal=deal, 
                          specs=specs,
                          user_joined=user_joined,
                          related_deals=related_deals)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page."""
    product = query_db('SELECT * FROM products WHERE id = ?', [product_id], one=True)
    
    if not product:
        flash('المنتج غير موجود', 'error')
        return redirect(url_for('index'))
    
    # Get active campaign for this product
    campaign = query_db('''
        SELECT c.*, 
               ROUND((1 - (? * 1.0 / ?)) * 100) as discount
        FROM campaigns c 
        WHERE c.product_id = ? AND c.status = "active"
        ORDER BY c.deadline ASC
        LIMIT 1
    ''', [product['deal_price'], product['original_price'], product_id], one=True)
    
    # Parse specs
    specs = json.loads(product['specs_json']) if product['specs_json'] else {}
    
    # Get related products
    related_products = query_db('''
        SELECT p.*, 
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM products p 
        WHERE p.category = ? AND p.id != ?
        ORDER BY RANDOM()
        LIMIT 4
    ''', [product['category'], product_id])
    
    return render_template('product_detail.html', 
                          product=product, 
                          campaign=campaign,
                          specs=specs,
                          related_products=related_products)

@app.route('/my-deals')
@login_required
def my_deals():
    """User dashboard - my deals."""
    user_id = session['user_id']
    
    # Get user's participated deals
    active_deals = query_db('''
        SELECT pa.*, c.target, c.current, c.deadline, c.status as campaign_status,
               p.name, p.image, p.deal_price,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM participants pa
        JOIN campaigns c ON pa.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        WHERE pa.user_id = ? AND pa.participant_status = "joined"
        ORDER BY pa.joined_at DESC
    ''', [user_id])
    
    processing_deals = query_db('''
        SELECT pa.*, c.target, c.current, c.deadline, c.status as campaign_status,
               p.name, p.image, p.deal_price,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM participants pa
        JOIN campaigns c ON pa.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        WHERE pa.user_id = ? AND pa.participant_status = "processing"
        ORDER BY pa.joined_at DESC
    ''', [user_id])
    
    completed_deals = query_db('''
        SELECT pa.*, c.target, c.current, c.deadline, c.status as campaign_status,
               p.name, p.image, p.deal_price,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM participants pa
        JOIN campaigns c ON pa.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        WHERE pa.user_id = ? AND pa.participant_status IN ("completed", "refunded")
        ORDER BY pa.joined_at DESC
    ''', [user_id])
    
    return render_template('my_deals.html',
                          active_deals=active_deals,
                          processing_deals=processing_deals,
                          completed_deals=completed_deals)

@app.route('/notifications')
@login_required
def notifications():
    """User notifications page."""
    user_id = session['user_id']
    user_notifications = get_user_notifications(user_id, limit=50)
    
    # Mark all as read
    execute_db('UPDATE notifications SET is_read = 1 WHERE user_id = ?', [user_id])
    
    return render_template('notifications.html', notifications=user_notifications)

@app.route('/api/notifications')
@login_required
def api_notifications():
    """Get user notifications (JSON)."""
    user_id = session['user_id']
    notifications = get_user_notifications(user_id, limit=10)
    unread_count = get_unread_notification_count(user_id)
    
    result = []
    for n in notifications:
        result.append({
            'id': n['id'],
            'title': n['title'],
            'message': n['message'],
            'type': n['type'],
            'is_read': n['is_read'],
            'created_at': n['created_at'].strftime('%Y-%m-%d %H:%M') if n['created_at'] else None
        })
    
    return jsonify({'notifications': result, 'unread_count': unread_count})

@app.route('/api/notifications/mark-read', methods=['POST'])
@login_required
def mark_notifications_read():
    """Mark all notifications as read."""
    user_id = session['user_id']
    execute_db('UPDATE notifications SET is_read = 1 WHERE user_id = ?', [user_id])
    return jsonify({'success': True})

@app.route('/support')
def support():
    """Support center page."""
    # Get FAQs
    faqs = query_db('SELECT * FROM faqs ORDER BY category, id')
    
    # Group FAQs by category
    faq_categories = {}
    for faq in faqs:
        cat = faq['category']
        if cat not in faq_categories:
            faq_categories[cat] = []
        faq_categories[cat].append(faq)
    
    return render_template('support.html', faq_categories=faq_categories)

@app.route('/about')
def about():
    """About us page."""
    return render_template('about.html')

# ============================================================
# ROUTES - AUTH
# ============================================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page."""
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        
        user = query_db('SELECT * FROM users WHERE email = ?', [email], one=True)
        
        if user and check_password_hash(user['password_hash'], password):
            # Check if user is blocked
            if user['is_blocked']:
                reason = user['blocked_reason'] or 'مخالفة لشروط الاستخدام'
                flash(f'حسابك محظور. السبب: {reason}', 'error')
                return render_template('login.html')
            
            session['user_id'] = user['id']
            session['user_name'] = user['first_name']
            flash('مرحباً بعودتك!', 'success')
            
            next_url = request.args.get('next')
            if next_url:
                return redirect(next_url)
            return redirect(url_for('index'))
        else:
            flash('البريد الإلكتروني أو كلمة المرور غير صحيحة', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Register page."""
    if 'user_id' in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip().lower()
        phone = request.form.get('phone', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        errors = []
        
        # Validation
        if not first_name or len(first_name) < 2:
            errors.append('الاسم الأول يجب أن يكون حرفين على الأقل')
        
        if not last_name or len(last_name) < 2:
            errors.append('اسم العائلة يجب أن يكون حرفين على الأقل')
        
        if not email or '@' not in email:
            errors.append('البريد الإلكتروني غير صالح')
        
        # Libyan phone validation: must start with 09 and be exactly 10 digits
        if not phone or not phone.startswith('09') or len(phone) != 10 or not phone.isdigit():
            errors.append('رقم الهاتف يجب أن يبدأ بـ 09 ويتكون من 10 أرقام')
        
        if len(password) < 8:
            errors.append('كلمة المرور يجب أن تكون 8 أحرف على الأقل')
        
        if not any(c.isalpha() for c in password) or not any(c.isdigit() for c in password):
            errors.append('كلمة المرور يجب أن تحتوي على أحرف وأرقام')
        
        if password != confirm_password:
            errors.append('كلمات المرور غير متطابقة')
        
        # Check existing email/phone
        existing_email = query_db('SELECT id FROM users WHERE email = ?', [email], one=True)
        if existing_email:
            errors.append('البريد الإلكتروني مستخدم بالفعل')
        
        existing_phone = query_db('SELECT id FROM users WHERE phone = ?', [phone], one=True)
        if existing_phone:
            errors.append('رقم الهاتف مستخدم بالفعل')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('register.html')
        
        # Create user
        password_hash = generate_password_hash(password)
        user_id = execute_db('''
            INSERT INTO users (first_name, last_name, email, phone, password_hash, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', [first_name, last_name, email, phone, password_hash, datetime.now()])
        
        session['user_id'] = user_id
        session['user_name'] = first_name
        flash('تم إنشاء حسابك بنجاح!', 'success')
        return redirect(url_for('index'))
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    """Logout."""
    session.clear()
    flash('تم تسجيل الخروج بنجاح', 'success')
    return redirect(url_for('index'))

# ============================================================
# ROUTES - API
# ============================================================

@app.route('/api/join-deal', methods=['POST'])
@login_required
def join_deal():
    """Join a deal."""
    data = request.get_json()
    campaign_id = data.get('campaign_id')
    
    if not campaign_id:
        return jsonify({'success': False, 'message': 'معرف الصفقة مطلوب'}), 400
    
    user_id = session['user_id']
    user = get_current_user()
    
    # Check if campaign exists and is active
    campaign = query_db('''
        SELECT c.*, p.name FROM campaigns c
        JOIN products p ON c.product_id = p.id
        WHERE c.id = ? AND c.status = "active"
    ''', [campaign_id], one=True)
    
    if not campaign:
        return jsonify({'success': False, 'message': 'الصفقة غير موجودة أو منتهية'}), 404
    
    # Check if already joined
    existing = query_db(
        'SELECT * FROM participants WHERE campaign_id = ? AND user_id = ?',
        [campaign_id, user_id], one=True
    )
    
    if existing:
        return jsonify({'success': False, 'message': 'أنت مشترك بالفعل في هذه الصفقة'}), 400
    
    # Check phone duplicate
    phone_exists = query_db(
        'SELECT * FROM participants WHERE campaign_id = ? AND user_phone = ?',
        [campaign_id, user['phone']], one=True
    )
    
    if phone_exists:
        return jsonify({'success': False, 'message': 'رقم الهاتف مسجل بالفعل في هذه الصفقة'}), 400
    
    # Join the deal
    try:
        execute_db('''
            INSERT INTO participants (campaign_id, user_id, user_phone, participant_status, joined_at)
            VALUES (?, ?, ?, "joined", ?)
        ''', [campaign_id, user_id, user['phone'], datetime.now()])
        
        # Update campaign current count
        execute_db('UPDATE campaigns SET current = current + 1 WHERE id = ?', [campaign_id])
        
        # Check if campaign reached target
        updated_campaign = query_db('SELECT * FROM campaigns WHERE id = ?', [campaign_id], one=True)
        if updated_campaign['current'] >= updated_campaign['target']:
            execute_db('UPDATE campaigns SET status = "success" WHERE id = ?', [campaign_id])
            execute_db('UPDATE participants SET participant_status = "processing" WHERE campaign_id = ?', [campaign_id])
        
        return jsonify({
            'success': True, 
            'message': 'تم التسجيل بنجاح!',
            'new_count': updated_campaign['current'],
            'target': updated_campaign['target'],
            'product_name': campaign['name']
        })
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'message': 'حدث خطأ، ربما أنت مشترك بالفعل'}), 400

@app.route('/api/submit-ticket', methods=['POST'])
def submit_ticket():
    """Submit support ticket."""
    data = request.get_json()
    
    subject = data.get('subject', '').strip()
    category = data.get('category', '').strip()
    message = data.get('message', '').strip()
    email = data.get('email', '').strip()
    
    if not all([subject, category, message]):
        return jsonify({'success': False, 'message': 'جميع الحقول مطلوبة'}), 400
    
    user_id = session.get('user_id')
    
    execute_db('''
        INSERT INTO support_tickets (user_id, subject, category, message, status, created_at)
        VALUES (?, ?, ?, ?, "open", ?)
    ''', [user_id, subject, category, message, datetime.now()])
    
    return jsonify({'success': True, 'message': 'تم إرسال طلبك بنجاح! سنتواصل معك قريباً'})

@app.route('/api/deals')
def get_deals():
    """Get deals with filters (for AJAX)."""
    category = request.args.get('category', '')
    sort = request.args.get('sort', 'newest')
    search = request.args.get('search', '')
    
    query = '''
        SELECT c.id, c.target, c.current, c.deadline, c.status,
               p.name, p.category, p.original_price, p.deal_price, 
               p.image, p.description, p.is_hot,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c 
        JOIN products p ON c.product_id = p.id 
        WHERE c.status = "active"
    '''
    params = []
    
    if category:
        query += ' AND p.category = ?'
        params.append(category)
    
    if search:
        query += ' AND (p.name LIKE ? OR p.description LIKE ?)'
        params.extend([f'%{search}%', f'%{search}%'])
    
    if sort == 'ending_soon':
        query += ' ORDER BY c.deadline ASC'
    elif sort == 'highest_discount':
        query += ' ORDER BY discount DESC'
    elif sort == 'most_joined':
        query += ' ORDER BY c.current DESC'
    else:
        query += ' ORDER BY c.created_at DESC'
    
    deals = query_db(query, params)
    
    result = []
    for deal in deals:
        result.append({
            'id': deal['id'],
            'name': deal['name'],
            'category': deal['category'],
            'original_price': deal['original_price'],
            'deal_price': deal['deal_price'],
            'discount': deal['discount'],
            'image': deal['image'],
            'description': deal['description'],
            'is_hot': deal['is_hot'],
            'target': deal['target'],
            'current': deal['current'],
            'deadline': deal['deadline'],
            'status': deal['status']
        })
    
    return jsonify(result)

@app.route('/api/check-auth')
def check_auth():
    """Check if user is authenticated."""
    if 'user_id' in session:
        return jsonify({'authenticated': True, 'user_name': session.get('user_name')})
    return jsonify({'authenticated': False})

@app.route('/api/setup-admin')
def setup_admin():
    """One-time setup to create admin user and add necessary columns."""
    db = get_db()
    messages = []
    
    # Check if is_admin column exists in users
    user_columns = [col[1] for col in db.execute("PRAGMA table_info(users)").fetchall()]
    if 'is_admin' not in user_columns:
        db.execute('ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0')
        db.commit()
        messages.append('Added is_admin column')
    
    if 'is_blocked' not in user_columns:
        db.execute('ALTER TABLE users ADD COLUMN is_blocked INTEGER DEFAULT 0')
        db.commit()
        messages.append('Added is_blocked column')
    
    if 'blocked_reason' not in user_columns:
        db.execute('ALTER TABLE users ADD COLUMN blocked_reason TEXT')
        db.commit()
        messages.append('Added blocked_reason column')
    
    # Check if admin_reply column exists in support_tickets
    ticket_columns = [col[1] for col in db.execute("PRAGMA table_info(support_tickets)").fetchall()]
    if 'admin_reply' not in ticket_columns:
        db.execute('ALTER TABLE support_tickets ADD COLUMN admin_reply TEXT')
        db.commit()
        messages.append('Added admin_reply column')
    
    if 'replied_at' not in ticket_columns:
        db.execute('ALTER TABLE support_tickets ADD COLUMN replied_at TIMESTAMP')
        db.commit()
        messages.append('Added replied_at column')
    
    # Create notifications table if not exists
    db.execute('''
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
    db.commit()
    messages.append('Ensured notifications table exists')
    
    # Check if admin exists
    admin = query_db('SELECT id FROM users WHERE email = ?', ['admin@safqa.ly'], one=True)
    if admin:
        return jsonify({'status': 'Admin already exists', 'email': 'admin@safqa.ly', 'migrations': messages})
    
    # Create admin
    password_hash = generate_password_hash('Admin@2026')
    execute_db('''
        INSERT INTO users (first_name, last_name, email, phone, password_hash, is_admin, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', ['Adam', 'Tale', 'admin@safqa.ly', '0919981147', password_hash, 1, datetime.now()])
    messages.append('Created admin user')
    
    return jsonify({
        'status': 'Admin created successfully',
        'email': 'admin@safqa.ly',
        'password': 'Admin@2026',
        'migrations': messages
    })

# ============================================================
# ADMIN DASHBOARD ROUTES
# ============================================================

@app.route('/admin')
@admin_required
def admin_dashboard():
    """Admin dashboard home."""
    # Get stats
    total_users = query_db('SELECT COUNT(*) as count FROM users', one=True)['count']
    total_orders = query_db('SELECT COUNT(*) as count FROM participants', one=True)['count']
    total_deals = query_db('SELECT COUNT(*) as count FROM campaigns', one=True)['count']
    active_deals = query_db('SELECT COUNT(*) as count FROM campaigns WHERE status = "active"', one=True)['count']
    open_tickets = query_db('SELECT COUNT(*) as count FROM support_tickets WHERE status = "open"', one=True)['count']
    
    # Revenue estimate (sum of deal_price * participants for successful campaigns)
    revenue_data = query_db('''
        SELECT COALESCE(SUM(p.deal_price), 0) as revenue
        FROM participants pt
        JOIN campaigns c ON pt.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        WHERE c.status = "success"
    ''', one=True)
    total_revenue = revenue_data['revenue'] if revenue_data else 0
    
    # Recent orders (participants)
    recent_orders = query_db('''
        SELECT pt.*, u.first_name, u.last_name, u.email, u.phone,
               p.name as product_name, p.deal_price, c.status as campaign_status
        FROM participants pt
        JOIN users u ON pt.user_id = u.id
        JOIN campaigns c ON pt.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        ORDER BY pt.joined_at DESC
        LIMIT 10
    ''')
    
    # Recent users
    recent_users = query_db('''
        SELECT * FROM users ORDER BY created_at DESC LIMIT 5
    ''')
    
    # Recent tickets
    recent_tickets = query_db('''
        SELECT t.*, u.first_name, u.last_name, u.email
        FROM support_tickets t
        LEFT JOIN users u ON t.user_id = u.id
        ORDER BY t.created_at DESC
        LIMIT 5
    ''')
    
    # Get online visitors
    online_count = get_online_count()
    online_list = get_online_visitors_list()
    
    return render_template('admin/dashboard.html',
                           total_users=total_users,
                           total_orders=total_orders,
                           total_deals=total_deals,
                           active_deals=active_deals,
                           open_tickets=open_tickets,
                           total_revenue=total_revenue,
                           recent_orders=recent_orders,
                           recent_users=recent_users,
                           recent_tickets=recent_tickets,
                           online_count=online_count,
                           online_visitors=online_list)

@app.route('/admin/users')
@admin_required
def admin_users():
    """Admin users list."""
    search = request.args.get('search', '')
    
    if search:
        users = query_db('''
            SELECT u.*, 
                   (SELECT COUNT(*) FROM participants WHERE user_id = u.id) as order_count
            FROM users u
            WHERE u.first_name LIKE ? OR u.last_name LIKE ? OR u.email LIKE ? OR u.phone LIKE ?
            ORDER BY u.created_at DESC
        ''', [f'%{search}%', f'%{search}%', f'%{search}%', f'%{search}%'])
    else:
        users = query_db('''
            SELECT u.*, 
                   (SELECT COUNT(*) FROM participants WHERE user_id = u.id) as order_count
            FROM users u
            ORDER BY u.created_at DESC
        ''')
    
    return render_template('admin/users.html', users=users, search=search)

@app.route('/admin/user/<int:user_id>/block', methods=['POST'])
@admin_required
def admin_block_user(user_id):
    """Block a user."""
    reason = request.form.get('reason', 'مخالفة لشروط الاستخدام')
    
    # Get user info
    user = query_db('SELECT * FROM users WHERE id = ?', [user_id], one=True)
    if not user:
        flash('المستخدم غير موجود', 'error')
        return redirect(url_for('admin_users'))
    
    # Can't block admin
    if user['is_admin']:
        flash('لا يمكن حظر المدير', 'error')
        return redirect(url_for('admin_users'))
    
    # Block the user
    execute_db('UPDATE users SET is_blocked = 1, blocked_reason = ? WHERE id = ?', [reason, user_id])
    
    # Send notification
    send_notification(
        user_id=user_id,
        title='تم حظر حسابك',
        message=f'تم حظر حسابك من الموقع. السبب: {reason}. للاستفسار تواصل مع الدعم.',
        notif_type='error'
    )
    
    flash(f'تم حظر المستخدم {user["first_name"]} {user["last_name"]}', 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/user/<int:user_id>/unblock', methods=['POST'])
@admin_required
def admin_unblock_user(user_id):
    """Unblock a user."""
    # Unblock the user
    execute_db('UPDATE users SET is_blocked = 0, blocked_reason = NULL WHERE id = ?', [user_id])
    
    # Send notification
    send_notification(
        user_id=user_id,
        title='تم إلغاء الحظر',
        message='تم إلغاء حظر حسابك. يمكنك الآن استخدام الموقع بشكل طبيعي.',
        notif_type='success'
    )
    
    flash('تم إلغاء حظر المستخدم', 'success')
    return redirect(url_for('admin_users'))

@app.route('/admin/orders')
@admin_required
def admin_orders():
    """Admin orders list."""
    status = request.args.get('status', '')
    search = request.args.get('search', '')
    
    query = '''
        SELECT pt.*, u.first_name, u.last_name, u.email, u.phone,
               p.name as product_name, p.deal_price, p.image,
               c.status as campaign_status, c.target, c.current
        FROM participants pt
        JOIN users u ON pt.user_id = u.id
        JOIN campaigns c ON pt.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        WHERE 1=1
    '''
    params = []
    
    if status:
        query += ' AND pt.participant_status = ?'
        params.append(status)
    
    if search:
        query += ' AND (u.first_name LIKE ? OR u.last_name LIKE ? OR u.phone LIKE ? OR p.name LIKE ?)'
        params.extend([f'%{search}%', f'%{search}%', f'%{search}%', f'%{search}%'])
    
    query += ' ORDER BY pt.joined_at DESC'
    
    orders = query_db(query, params)
    
    return render_template('admin/orders.html', orders=orders, status=status, search=search)

@app.route('/admin/tickets')
@admin_required
def admin_tickets():
    """Admin support tickets list."""
    status = request.args.get('status', '')
    
    if status:
        tickets = query_db('''
            SELECT t.*, u.first_name, u.last_name, u.email, u.phone
            FROM support_tickets t
            LEFT JOIN users u ON t.user_id = u.id
            WHERE t.status = ?
            ORDER BY t.created_at DESC
        ''', [status])
    else:
        tickets = query_db('''
            SELECT t.*, u.first_name, u.last_name, u.email, u.phone
            FROM support_tickets t
            LEFT JOIN users u ON t.user_id = u.id
            ORDER BY t.created_at DESC
        ''')
    
    return render_template('admin/tickets.html', tickets=tickets, status=status)

@app.route('/admin/ticket/<int:ticket_id>/update', methods=['POST'])
@admin_required
def admin_update_ticket(ticket_id):
    """Update ticket status."""
    new_status = request.form.get('status', 'open')
    execute_db('UPDATE support_tickets SET status = ? WHERE id = ?', [new_status, ticket_id])
    flash('تم تحديث حالة التذكرة', 'success')
    return redirect(url_for('admin_tickets'))

@app.route('/admin/ticket/<int:ticket_id>')
@admin_required
def admin_view_ticket(ticket_id):
    """View ticket details."""
    ticket = query_db('''
        SELECT t.*, u.first_name, u.last_name, u.email, u.phone
        FROM support_tickets t
        LEFT JOIN users u ON t.user_id = u.id
        WHERE t.id = ?
    ''', [ticket_id], one=True)
    
    if not ticket:
        flash('التذكرة غير موجودة', 'error')
        return redirect(url_for('admin_tickets'))
    
    return render_template('admin/ticket_detail.html', ticket=ticket)

@app.route('/admin/ticket/<int:ticket_id>/reply', methods=['POST'])
@admin_required
def admin_reply_ticket(ticket_id):
    """Reply to a support ticket."""
    reply = request.form.get('reply', '').strip()
    new_status = request.form.get('status', 'in_progress')
    
    if not reply:
        flash('الرجاء كتابة رد', 'error')
        return redirect(url_for('admin_view_ticket', ticket_id=ticket_id))
    
    # Update ticket with reply
    execute_db('''
        UPDATE support_tickets 
        SET admin_reply = ?, status = ?, replied_at = ?
        WHERE id = ?
    ''', [reply, new_status, datetime.now(), ticket_id])
    
    flash('تم إرسال الرد بنجاح', 'success')
    return redirect(url_for('admin_view_ticket', ticket_id=ticket_id))

@app.route('/admin/order/<int:order_id>/cancel', methods=['POST'])
@admin_required
def admin_cancel_order(order_id):
    """Cancel a user's order (remove from deal)."""
    reason = request.form.get('reason', 'تم إلغاء طلبك من قبل الإدارة')
    
    # Get the order details with product name
    order = query_db('''
        SELECT pt.*, c.id as campaign_id, c.current, p.name as product_name, pt.user_id
        FROM participants pt
        JOIN campaigns c ON pt.campaign_id = c.id
        JOIN products p ON c.product_id = p.id
        WHERE pt.id = ?
    ''', [order_id], one=True)
    
    if not order:
        flash('الطلب غير موجود', 'error')
        return redirect(url_for('admin_orders'))
    
    # Send notification to user
    send_notification(
        user_id=order['user_id'],
        title='تم إلغاء طلبك',
        message=f'تم إلغاء طلبك للمنتج "{order["product_name"]}". السبب: {reason}',
        notif_type='warning'
    )
    
    # Delete the participant
    execute_db('DELETE FROM participants WHERE id = ?', [order_id])
    
    # Decrement the campaign current count
    execute_db('UPDATE campaigns SET current = current - 1 WHERE id = ? AND current > 0', [order['campaign_id']])
    
    flash('تم إلغاء الطلب وإرسال إشعار للمستخدم', 'success')
    return redirect(url_for('admin_orders'))

@app.route('/admin/deals')
@admin_required
def admin_deals():
    """Admin deals/campaigns list."""
    status = request.args.get('status', '')
    
    query = '''
        SELECT c.*, p.name as product_name, p.original_price, p.deal_price, p.image,
               (SELECT COUNT(*) FROM participants WHERE campaign_id = c.id) as participant_count,
               ROUND((1 - (p.deal_price * 1.0 / p.original_price)) * 100) as discount
        FROM campaigns c
        JOIN products p ON c.product_id = p.id
        WHERE 1=1
    '''
    params = []
    
    if status:
        query += ' AND c.status = ?'
        params.append(status)
    
    query += ' ORDER BY c.created_at DESC'
    
    deals = query_db(query, params)
    
    return render_template('admin/deals.html', deals=deals, status=status)

# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def not_found_error(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('500.html'), 500

# ============================================================
# RUN
# ============================================================

if __name__ == '__main__':
    app.run(debug=True, port=5000)
