# صفقة SAFQA - منصة الشراء الجماعي
# SAFQA - Group Buying Platform

Premium group buying platform built with Flask monolith architecture.

## ✨ Features

- **29+ Products** across 7 categories
- **28 Active Campaigns** with realistic engagement
- **RTL/LTR Support** - Arabic (default) and English
- **Animated Aurora Background** - Smooth moving blobs
- **Cinematic Intro** - 8-second splash with LTR text animation
- **Premium UI/UX** - Glass effects, glow animations, stagger reveals
- **Complete Auth System** - Registration with Libyan phone validation
- **Deal Management** - Join deals, track progress, countdown timers
- **Support Center** - Searchable FAQs, ticket system, live chat stub
- **Payment UI** - Sadad, Card, Cash on Delivery (mock)

## 🚀 Quick Start

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Seed the database
python seed.py

# 4. Run the application
python app.py
```

Open http://localhost:5000 in your browser.

## 📁 Project Structure

```
safqa-monolith/
├── app.py              # Flask application (routes + API)
├── seed.py             # Database initialization & seeding
├── requirements.txt    # Python dependencies
├── safqa.db           # SQLite database (created on seed)
├── static/
│   ├── css/
│   │   └── style.css  # Premium dark theme CSS
│   ├── js/
│   │   └── main.js    # SPA router & animations
│   ├── media/
│   │   └── intro.mp4  # (Place your intro video here)
│   └── images/
└── templates/
    └── index.html     # Main template with all modals
```

## 🎨 Brand Colors

| Color | Hex | Usage |
|-------|-----|-------|
| Base BG | `#070B1A` | Main background |
| Secondary BG | `#0B1229` | Sections |
| Card Surface | `#0E1733` | Cards with glass effect |
| Primary | `#00E5FF` | Electric Cyan - CTAs |
| Secondary | `#18F0C8` | Teal - Gradients |
| Aurora | `#7C3AED` | Purple - Subtle accents |
| Gold | `#F5C542` | Discounts, badges, success |
| Text Primary | `#EAF2FF` | Main text |

## 📱 Pages

1. **Home** - Hero, stats, hot deals, categories, how it works
2. **Hot Deals** - Featured deals with glow effects
3. **Categories** - Filter by category, search, sort
4. **My Deals** - User's joined deals with status tracking
5. **Support** - FAQs, ticket form, live chat widget
6. **About** - Company story and values

## 🔐 Auth Validation

- **Email**: Standard email format
- **Phone**: Libyan format (09XXXXXXXX - exactly 10 digits)
- **Password**: Minimum 8 characters with letters AND numbers

## 💳 Payment Methods (Mock UI)

- Sadad (ساداد)
- Bank Card (Visa/Mastercard)
- Cash on Delivery

## 🎬 Intro Video

Place your intro video at `static/media/intro.mp4`. The intro plays for 8 seconds with animated text overlay (always LTR from left):

> "this place about to blow"
> "let the crazy out"
> "and lets make the deals"

## 📝 API Endpoints

### Auth
- `POST /api/register` - Register new user
- `POST /api/login` - Login
- `POST /api/logout` - Logout
- `GET /api/me` - Get current user

### Products & Campaigns
- `GET /api/products` - List products
- `GET /api/products/<id>` - Get product
- `GET /api/categories` - List categories
- `GET /api/campaigns` - List campaigns
- `GET /api/campaigns/<id>` - Get campaign
- `POST /api/campaigns/<id>/join` - Join campaign

### User
- `GET /api/my-deals` - User's deals

### Support
- `GET /api/faqs` - List FAQs
- `POST /api/support/ticket` - Create ticket

### Stats
- `GET /api/stats` - Platform statistics

## 🌐 Language Toggle

- Arabic (default) - RTL
- English - LTR

Language preference is saved to localStorage.

## 📦 Database Schema

- `users` - User accounts
- `products` - Product catalog
- `campaigns` - Active deals
- `participants` - Deal participants (UNIQUE: campaign_id + user_id)
- `support_tickets` - Customer tickets
- `faqs` - FAQ content (AR + EN)

---

Built with ❤️ for Libya
