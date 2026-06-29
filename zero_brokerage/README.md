# Zero Brokerage 🏪
### India's Zero-Commission Buy & Sell Marketplace
**Admin:** Yash Lomate | Built with Django + SQLite

---

## ✨ Features
- 🛒 **Buy & Sell** products — like OlX, zero commission
- 📸 **Photo upload** — multiple images per listing
- 🎬 **Video upload** — showcase your product
- 💰 **Price + Payment Options** — UPI, Cash on Delivery, Bank Transfer, Card
- 📧 **Auto Email** — buyer & seller both get confirmation emails
- 📞 **Contact Number** — direct seller contact on every listing
- 🔍 **Search & Filter** — by keyword, category, price range
- 📦 **12 Categories** — Mobiles, Cars, Electronics, Furniture, etc.
- 👤 **User Dashboard** — manage listings & purchases
- 🔒 **Admin Panel** — full control for Yash Lomate at `/admin`

---

## 🚀 Quick Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Seed categories + create admin (Yash Lomate)
```bash
python manage.py seed_data
```
Admin credentials:
- **Username:** `yashlomate`
- **Password:** `admin1234`

### 4. Start the server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

Admin panel: http://127.0.0.1:8000/admin

---

## 📧 Email Setup (for real emails)

In `zero_brokerage/settings.py`, update:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST_USER = 'your@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```
> During development, emails print to console by default.

---

## 📁 Project Structure
```
zero_brokerage/
├── manage.py
├── requirements.txt
├── zero_brokerage/          # Main Django project
│   ├── settings.py
│   ├── urls.py
│   └── static/css/style.css
├── listings/                # Listings app
│   ├── models.py            # Listing, Category, Purchase, Image, Video
│   ├── views.py             # All views
│   ├── forms.py             # Forms
│   ├── admin.py             # Admin config
│   └── email_utils.py       # Email notifications
├── users/                   # Users app
│   ├── models.py            # UserProfile
│   ├── views.py
│   └── forms.py
├── templates/               # All HTML templates
│   ├── base.html
│   ├── listings/
│   │   ├── home.html
│   │   ├── detail.html
│   │   ├── create.html
│   │   ├── buy.html
│   │   ├── purchase_success.html
│   │   └── dashboard.html
│   └── registration/
│       ├── login.html
│       ├── register.html
│       └── profile.html
└── media/                   # Uploaded photos & videos
```

---

## 🎨 Tech Stack
- **Backend:** Django 4.2 (Python)
- **Database:** SQLite (zero config, upgrade to PostgreSQL anytime)
- **Frontend:** Vanilla HTML/CSS (no heavy frameworks)
- **Auth:** Django built-in authentication
- **Email:** Django email framework (SMTP / console)
- **File Storage:** Local disk (media/)

---

Made with ❤️ by Yash Lomate | Zero Brokerage
