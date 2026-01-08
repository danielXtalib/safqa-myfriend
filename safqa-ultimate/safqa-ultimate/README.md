# 🎯 صفقة SAFQA - Premium Group Buying Platform

<div align="center">

```
███████╗ █████╗ ███████╗ ██████╗  █████╗ 
██╔════╝██╔══██╗██╔════╝██╔═══██╗██╔══██╗
███████╗███████║█████╗  ██║   ██║███████║
╚════██║██╔══██║██╔══╝  ██║▄▄ ██║██╔══██║
███████║██║  ██║██║     ╚██████╔╝██║  ██║
╚══════╝╚═╝  ╚═╝╚═╝      ╚══▀▀═╝ ╚═╝  ╚═╝
```

**Libya's #1 Group Buying Platform**

</div>

## ✨ Features

### 🎨 Premium UI/UX
- **Animated Aurora Background** - Living, breathing gradient blobs
- **Cinematic Intro Screen** - 8-second splash with animated text (LTR)
- **Glass Morphism Design** - Premium dark theme with neon accents
- **Mouse Parallax Glow** - Interactive cursor effects
- **Smooth Page Transitions** - SPA architecture with history API

### 🛒 Core Functionality
- **32+ Products** across 7 categories
- **28 Active Campaigns** with real progress tracking
- **Live Countdown Timers** - Real-time deal expiration
- **Motivational Messages** - Dynamic based on progress %
- **Duplicate Join Prevention** - DB + phone + device token checks

### 🌍 Internationalization
- **Arabic (RTL)** - Default language
- **English (LTR)** - Full translation
- **Language Toggle** - Saved to localStorage
- **Critical**: English intro text ALWAYS animates LTR from LEFT

### 🔐 Authentication
- Email/Password registration & login
- **Libyan Phone Validation** - Must be 09XXXXXXXX (10 digits)
- Password Requirements: 8+ chars, letters + numbers
- Session-based authentication

### 📱 Pages (All 11 Required)
1. **Home** - Hero, stats, hot deals, categories, how it works
2. **Hot Deals** - Dedicated page with gold styling
3. **Categories** - Search, filter, sort (ending/discount/popular)
4. **Deal Details Modal** - Progress, countdown, payment, join CTA
5. **Success Overlay** - Confetti animation + handshake
6. **Auth Modal** - Two-column with visual panel
7. **My Deals** - Status tabs (joined/processing/completed/refunded)
8. **Support** - FAQ accordion + ticket form
9. **About** - Story + values grid
10. **Product Details** - Via deal modal
11. **Footer** - 4-column layout

## 🎨 Brand Colors

| Element | Color |
|---------|-------|
| Base Background | `#070B1A`, `#0B1229` |
| Card Surface | `#0E1733` |
| Border | `#1C2A52` |
| Primary | `#00E5FF` (Cyan) |
| Secondary | `#18F0C8` (Teal) |
| Aurora | `#7C3AED` (Purple) |
| Gold (Discounts) | `#F5C542` |
| Text Primary | `#EAF2FF` |
| Text Secondary | `#A9B7D0` |

## 🚀 Quick Start

```bash
# Navigate to project
cd safqa-ultimate

# Create virtual environment
python -m venv venv

# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Seed database (idempotent)
python seed.py

# Run application
python app.py

# Open browser
# http://localhost:5000
```

## 📁 Project Structure

```
safqa-ultimate/
├── app.py                 # Flask application (15 API endpoints)
├── seed.py               # Database seeder (32 products, 28 campaigns)
├── requirements.txt      # Flask==3.0.0, Werkzeug==3.0.1
├── safqa.db             # SQLite database (created on seed)
├── static/
│   ├── css/
│   │   └── style.css    # Premium CSS (2400+ lines)
│   ├── js/
│   │   ├── main.js      # SPA JavaScript engine
│   │   └── vendor/      # Local libraries (if needed)
│   ├── media/
│   │   └── intro.mp4    # Placeholder for intro video
│   └── images/
│       └── logo.png     # Placeholder for logo
└── templates/
    └── index.html       # Main SPA template
```

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Create account
- `POST /api/auth/login` - Login
- `POST /api/auth/logout` - Logout
- `GET /api/auth/me` - Current user

### Products
- `GET /api/products` - List products
- `GET /api/products/<id>` - Product details
- `GET /api/categories` - List categories

### Campaigns
- `GET /api/campaigns` - List campaigns (with filters)
- `GET /api/campaigns/<id>` - Campaign details
- `POST /api/campaigns/<id>/join` - Join campaign

### User
- `GET /api/my-deals` - User's joined deals

### Support
- `GET /api/faqs` - FAQ list
- `POST /api/support/ticket` - Submit ticket

### Stats
- `GET /api/stats` - Platform statistics

## 💾 Database Schema

```sql
users (id, first_name, last_name, email UNIQUE, phone UNIQUE, password_hash)
products (id, name, category, original_price, deal_price, image, description, specs_json, is_hot)
campaigns (id, product_id, target, current, deadline, status)
participants (id, campaign_id, user_id, user_phone, participant_status) -- UNIQUE(campaign_id, user_id)
support_tickets (id, user_id, subject, category, message, status)
faqs (id, category, q_ar, a_ar, q_en, a_en)
```

## 🎬 Animations

- **Aurora Blobs**: 15s floating animation with scale and rotation
- **Intro Text**: Slide from left (translateX -100px → 0)
- **Stats Counters**: Count-up animation over 2 seconds
- **Deal Cards**: Hover lift + border glow
- **Progress Bars**: Shine sweep animation
- **Success Confetti**: 150 canvas particles with physics
- **Modals**: Scale + translate entrance
- **FAQ Accordion**: Max-height transition

## ⚠️ Important Notes

1. **Intro Video**: Add your own `intro.mp4` to `static/media/`
2. **Logo**: Add your logo to `static/images/`
3. **English Text Direction**: Intro text is forced LTR regardless of page direction
4. **Database**: Auto-created on first `python seed.py` run

## 📝 License

Built with ❤️ in Libya

---

**صفقة** - وفر أكثر مع الشراء الجماعي!
