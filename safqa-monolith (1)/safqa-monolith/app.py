"""
╔═══════════════════════════════════════════════════════════════════════════════╗
║                           صفقة SAFQA - Monolith                                ║
║                    Premium Group Buying Platform                                ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, g
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sqlite3
import os
import re
import json
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app.secret_key = os.urandom(24)
DATABASE = 'safqa.db'

# ══════════════════════════════════════════════════════════════════════════════
# DATABASE HELPERS
# ══════════════════════════════════════════════════════════════════════════════

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(error):
    db = g.pop('db', None)
    if db is not None:
        db.close()

def query_db(query, args=(), one=False):
    cur = get_db().execute(query, args)
    rv = cur.fetchall()
    cur.close()
    return (rv[0] if rv else None) if one else rv

def execute_db(query, args=()):
    db = get_db()
    cur = db.execute(query, args)
    db.commit()
    return cur.lastrowid

# ══════════════════════════════════════════════════════════════════════════════
# AUTH DECORATORS
# ══════════════════════════════════════════════════════════════════════════════

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            if request.is_json:
                return jsonify({'error': 'Login required', 'code': 'AUTH_REQUIRED'}), 401
            return redirect(url_for('home'))
        return f(*args, **kwargs)
    return decorated

def get_current_user():
    if 'user_id' in session:
        return query_db('SELECT * FROM users WHERE id = ?', [session['user_id']], one=True)
    return None

# ══════════════════════════════════════════════════════════════════════════════
# CONTEXT PROCESSOR
# ══════════════════════════════════════════════════════════════════════════════

@app.context_processor
def inject_globals():
    return {
        'current_user': get_current_user(),
        'now': datetime.now()
    }

# ══════════════════════════════════════════════════════════════════════════════
# PAGES
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/hot-deals')
def hot_deals():
    return render_template('index.html', page='hot-deals')

@app.route('/categories')
def categories():
    return render_template('index.html', page='categories')

@app.route('/my-deals')
def my_deals():
    return render_template('index.html', page='my-deals')

@app.route('/support')
def support():
    return render_template('index.html', page='support')

@app.route('/about')
def about():
    return render_template('index.html', page='about')

# ══════════════════════════════════════════════════════════════════════════════
# API: AUTH
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/api/register', methods=['POST'])
def api_register():
    data = request.get_json()
    
    # Validation
    first_name = data.get('first_name', '').strip()
    last_name = data.get('last_name', '').strip()
    email = data.get('email', '').strip().lower()
    phone = data.get('phone', '').strip()
    password = data.get('password', '')
    
    errors = []
    
    if not first_name or len(first_name) < 2:
        errors.append({'field': 'first_name', 'message': 'الاسم الأول مطلوب'})
    if not last_name or len(last_name) < 2:
        errors.append({'field': 'last_name', 'message': 'اسم العائلة مطلوب'})
    
    # Email validation
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_regex, email):
        errors.append({'field': 'email', 'message': 'البريد الإلكتروني غير صالح'})
    
    # Libyan phone validation: starts with 09, exactly 10 digits
    phone_regex = r'^09\d{8}$'
    if not re.match(phone_regex, phone):
        errors.append({'field': 'phone', 'message': 'رقم الهاتف يجب أن يبدأ بـ 09 ويتكون من 10 أرقام'})
    
    # Password validation: min 8 chars, letters + numbers
    if len(password) < 8:
        errors.append({'field': 'password', 'message': 'كلمة المرور يجب أن تكون 8 أحرف على الأقل'})
    elif not re.search(r'[a-zA-Z]', password) or not re.search(r'\d', password):
        errors.append({'field': 'password', 'message': 'كلمة المرور يجب أن تحتوي على حروف وأرقام'})
    
    if errors:
        return jsonify({'success': False, 'errors': errors}), 400
    
    # Check existing
    existing = query_db('SELECT id FROM users WHERE email = ? OR phone = ?', [email, phone], one=True)
    if existing:
        return jsonify({'success': False, 'errors': [{'field': 'email', 'message': 'البريد أو رقم الهاتف مسجل مسبقاً'}]}), 400
    
    # Create user
    password_hash = generate_password_hash(password)
    user_id = execute_db(
        'INSERT INTO users (first_name, last_name, email, phone, password_hash) VALUES (?, ?, ?, ?, ?)',
        [first_name, last_name, email, phone, password_hash]
    )
    
    session['user_id'] = user_id
    user = query_db('SELECT id, first_name, last_name, email, phone FROM users WHERE id = ?', [user_id], one=True)
    
    return jsonify({
        'success': True,
        'user': dict(user),
        'message': 'تم إنشاء الحساب بنجاح! 🎉'
    })

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.get_json()
    email = data.get('email', '').strip().lower()
    password = data.get('password', '')
    
    user = query_db('SELECT * FROM users WHERE email = ?', [email], one=True)
    
    if not user or not check_password_hash(user['password_hash'], password):
        return jsonify({'success': False, 'error': 'البريد أو كلمة المرور غير صحيحة'}), 401
    
    session['user_id'] = user['id']
    
    return jsonify({
        'success': True,
        'user': {
            'id': user['id'],
            'first_name': user['first_name'],
            'last_name': user['last_name'],
            'email': user['email'],
            'phone': user['phone']
        },
        'message': 'أهلاً بعودتك! 👋'
    })

@app.route('/api/logout', methods=['POST'])
def api_logout():
    session.pop('user_id', None)
    return jsonify({'success': True})

@app.route('/api/me')
def api_me():
    user = get_current_user()
    if user:
        return jsonify({
            'authenticated': True,
            'user': {
                'id': user['id'],
                'first_name': user['first_name'],
                'last_name': user['last_name'],
                'email': user['email'],
                'phone': user['phone']
            }
        })
    return jsonify({'authenticated': False})

# ══════════════════════════════════════════════════════════════════════════════
# API: PRODUCTS
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/api/products')
def api_products():
    category = request.args.get('category')
    is_hot = request.args.get('is_hot')
    search = request.args.get('search', '').strip()
    
    query = 'SELECT * FROM products WHERE 1=1'
    params = []
    
    if category and category != 'all':
        query += ' AND category = ?'
        params.append(category)
    
    if is_hot == '1':
        query += ' AND is_hot = 1'
    
    if search:
        query += ' AND (name LIKE ? OR description LIKE ?)'
        params.extend([f'%{search}%', f'%{search}%'])
    
    query += ' ORDER BY is_hot DESC, id DESC'
    
    products = query_db(query, params)
    return jsonify([dict(p) for p in products])

@app.route('/api/products/<int:product_id>')
def api_product(product_id):
    product = query_db('SELECT * FROM products WHERE id = ?', [product_id], one=True)
    if not product:
        return jsonify({'error': 'Product not found'}), 404
    return jsonify(dict(product))

@app.route('/api/categories')
def api_categories():
    categories = query_db('SELECT DISTINCT category FROM products ORDER BY category')
    return jsonify([c['category'] for c in categories])

# ══════════════════════════════════════════════════════════════════════════════
# API: CAMPAIGNS/DEALS
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/api/campaigns')
def api_campaigns():
    category = request.args.get('category')
    is_hot = request.args.get('is_hot')
    sort = request.args.get('sort', 'default')
    status = request.args.get('status', 'active')
    
    query = '''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, p.image, 
               p.description, p.specs_json, p.is_hot,
               ROUND((p.original_price - p.deal_price) * 100.0 / p.original_price) as discount
        FROM campaigns c
        JOIN products p ON c.product_id = p.id
        WHERE c.status = ?
    '''
    params = [status]
    
    if category and category != 'all':
        query += ' AND p.category = ?'
        params.append(category)
    
    if is_hot == '1':
        query += ' AND p.is_hot = 1'
    
    # Sorting
    if sort == 'ending':
        query += ' ORDER BY c.deadline ASC'
    elif sort == 'discount':
        query += ' ORDER BY discount DESC'
    elif sort == 'popular':
        query += ' ORDER BY c.current DESC'
    else:
        query += ' ORDER BY p.is_hot DESC, c.id DESC'
    
    campaigns = query_db(query, params)
    
    result = []
    for c in campaigns:
        campaign_dict = dict(c)
        # Calculate time remaining
        deadline_str = c['deadline']
        if isinstance(deadline_str, str):
            deadline = datetime.strptime(deadline_str, '%Y-%m-%d %H:%M:%S')
        else:
            deadline = deadline_str
        remaining = deadline - datetime.now()
        campaign_dict['time_remaining'] = max(0, int(remaining.total_seconds()))
        campaign_dict['progress'] = min(100, int((c['current'] / c['target']) * 100))
        campaign_dict['deadline'] = deadline.strftime('%Y-%m-%d %H:%M:%S')
        result.append(campaign_dict)
    
    return jsonify(result)

@app.route('/api/campaigns/<int:campaign_id>')
def api_campaign(campaign_id):
    campaign = query_db('''
        SELECT c.*, p.name, p.category, p.original_price, p.deal_price, p.image, 
               p.description, p.specs_json, p.is_hot,
               ROUND((p.original_price - p.deal_price) * 100.0 / p.original_price) as discount
        FROM campaigns c
        JOIN products p ON c.product_id = p.id
        WHERE c.id = ?
    ''', [campaign_id], one=True)
    
    if not campaign:
        return jsonify({'error': 'Campaign not found'}), 404
    
    result = dict(campaign)
    deadline_str = campaign['deadline']
    if isinstance(deadline_str, str):
        deadline = datetime.strptime(deadline_str, '%Y-%m-%d %H:%M:%S')
    else:
        deadline = deadline_str
    remaining = deadline - datetime.now()
    result['time_remaining'] = max(0, int(remaining.total_seconds()))
    result['progress'] = min(100, int((campaign['current'] / campaign['target']) * 100))
    result['deadline'] = deadline.strftime('%Y-%m-%d %H:%M:%S')
    
    # Check if current user joined
    if 'user_id' in session:
        participant = query_db(
            'SELECT * FROM participants WHERE campaign_id = ? AND user_id = ?',
            [campaign_id, session['user_id']], one=True
        )
        result['user_joined'] = participant is not None
        if participant:
            result['participant_status'] = participant['participant_status']
    else:
        result['user_joined'] = False
    
    return jsonify(result)

@app.route('/api/campaigns/<int:campaign_id>/join', methods=['POST'])
def api_join_campaign(campaign_id):
    if 'user_id' not in session:
        return jsonify({'error': 'يجب تسجيل الدخول للانضمام', 'code': 'AUTH_REQUIRED'}), 401
    
    user = get_current_user()
    data = request.get_json() or {}
    device_token = data.get('device_token')
    
    # Get campaign
    campaign = query_db('SELECT * FROM campaigns WHERE id = ? AND status = ?', [campaign_id, 'active'], one=True)
    if not campaign:
        return jsonify({'error': 'الصفقة غير متوفرة'}), 404
    
    # Check if already joined by user_id
    existing = query_db(
        'SELECT id FROM participants WHERE campaign_id = ? AND user_id = ?',
        [campaign_id, user['id']], one=True
    )
    if existing:
        return jsonify({'error': 'أنت مشترك في هذه الصفقة بالفعل', 'code': 'ALREADY_JOINED'}), 400
    
    # Check if phone already used for this campaign
    phone_exists = query_db(
        'SELECT id FROM participants WHERE campaign_id = ? AND user_phone = ?',
        [campaign_id, user['phone']], one=True
    )
    if phone_exists:
        return jsonify({'error': 'رقم الهاتف مستخدم في هذه الصفقة', 'code': 'PHONE_USED'}), 400
    
    # Add participant
    try:
        execute_db(
            'INSERT INTO participants (campaign_id, user_id, user_phone, participant_status) VALUES (?, ?, ?, ?)',
            [campaign_id, user['id'], user['phone'], 'joined']
        )
        
        # Update campaign current count
        execute_db('UPDATE campaigns SET current = current + 1 WHERE id = ?', [campaign_id])
        
        # Check if campaign reached target
        updated = query_db('SELECT current, target FROM campaigns WHERE id = ?', [campaign_id], one=True)
        if updated['current'] >= updated['target']:
            execute_db("UPDATE campaigns SET status = 'success' WHERE id = ?", [campaign_id])
            execute_db("UPDATE participants SET participant_status = 'processing' WHERE campaign_id = ?", [campaign_id])
        
        return jsonify({
            'success': True,
            'message': 'تم التسجيل بنجاح! 🎉',
            'new_count': updated['current']
        })
    except sqlite3.IntegrityError:
        return jsonify({'error': 'حدث خطأ، حاول مرة أخرى'}), 400

# ══════════════════════════════════════════════════════════════════════════════
# API: USER DEALS
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/api/my-deals')
@login_required
def api_my_deals():
    user_id = session['user_id']
    status_filter = request.args.get('status')
    
    query = '''
        SELECT p.*, c.id as campaign_id, c.target, c.current, c.deadline, c.status as campaign_status,
               pr.name, pr.category, pr.original_price, pr.deal_price, pr.image, pr.is_hot,
               ROUND((pr.original_price - pr.deal_price) * 100.0 / pr.original_price) as discount
        FROM participants p
        JOIN campaigns c ON p.campaign_id = c.id
        JOIN products pr ON c.product_id = pr.id
        WHERE p.user_id = ?
    '''
    params = [user_id]
    
    if status_filter and status_filter != 'all':
        query += ' AND p.participant_status = ?'
        params.append(status_filter)
    
    query += ' ORDER BY p.joined_at DESC'
    
    deals = query_db(query, params)
    
    result = []
    for d in deals:
        deal_dict = dict(d)
        deadline_str = d['deadline']
        if isinstance(deadline_str, str):
            deadline = datetime.strptime(deadline_str, '%Y-%m-%d %H:%M:%S')
        else:
            deadline = deadline_str
        remaining = deadline - datetime.now()
        deal_dict['time_remaining'] = max(0, int(remaining.total_seconds()))
        deal_dict['progress'] = min(100, int((d['current'] / d['target']) * 100))
        deal_dict['deadline'] = deadline.strftime('%Y-%m-%d %H:%M:%S')
        result.append(deal_dict)
    
    return jsonify(result)

# ══════════════════════════════════════════════════════════════════════════════
# API: SUPPORT
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/api/faqs')
def api_faqs():
    category = request.args.get('category')
    search = request.args.get('search', '').strip()
    
    query = 'SELECT * FROM faqs WHERE 1=1'
    params = []
    
    if category and category != 'all':
        query += ' AND category = ?'
        params.append(category)
    
    if search:
        query += ' AND (q_ar LIKE ? OR a_ar LIKE ? OR q_en LIKE ? OR a_en LIKE ?)'
        params.extend([f'%{search}%'] * 4)
    
    query += ' ORDER BY id'
    
    faqs = query_db(query, params)
    return jsonify([dict(f) for f in faqs])

@app.route('/api/support/ticket', methods=['POST'])
@login_required
def api_create_ticket():
    data = request.get_json()
    user_id = session['user_id']
    
    subject = data.get('subject', '').strip()
    category = data.get('category', '').strip()
    message = data.get('message', '').strip()
    
    if not subject or not category or not message:
        return jsonify({'error': 'جميع الحقول مطلوبة'}), 400
    
    ticket_id = execute_db(
        'INSERT INTO support_tickets (user_id, subject, category, message, status) VALUES (?, ?, ?, ?, ?)',
        [user_id, subject, category, message, 'open']
    )
    
    return jsonify({
        'success': True,
        'ticket_id': ticket_id,
        'message': 'تم إرسال طلبك بنجاح، سنتواصل معك قريباً'
    })

# ══════════════════════════════════════════════════════════════════════════════
# API: STATS
# ══════════════════════════════════════════════════════════════════════════════

@app.route('/api/stats')
def api_stats():
    # Get real counts and add realistic baseline
    users = query_db('SELECT COUNT(*) as c FROM users', one=True)['c']
    active_deals = query_db("SELECT COUNT(*) as c FROM campaigns WHERE status = 'active'", one=True)['c']
    completed = query_db("SELECT COUNT(*) as c FROM campaigns WHERE status = 'success'", one=True)['c']
    total_participants = query_db('SELECT COUNT(*) as c FROM participants', one=True)['c']
    
    return jsonify({
        'total_users': users + 2156,
        'active_deals': active_deals,
        'completed_deals': completed + 127,
        'total_participants': total_participants + 3842,
        'average_saving': 28,
        'satisfaction_rate': 96
    })

# ══════════════════════════════════════════════════════════════════════════════
# RUN
# ══════════════════════════════════════════════════════════════════════════════

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
