# 🌱 AgriConnect Backend

A Flask-based agricultural application backend for small-scale farmers in Kenya/Africa. Features commodity price sharing, agronomy tips, marketplace, and reminders to help farmers make better decisions and reduce food waste.

## 🗄️ Database Setup (MySQL)

### Prerequisites
- MySQL Server installed and running
- Python 3.8+ with virtual environment

### 1. Create MySQL Database
```sql
CREATE DATABASE agriconnect CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure Environment Variables
Copy `env_template.txt` to `.env` and update with your MySQL credentials:
```bash
MYSQL_HOST=localhost
MYSQL_PORT=3306
MYSQL_USER=root
MYSQL_PASSWORD=your_password
MYSQL_DATABASE=agriconnect
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Initialize Database
```bash
python init_db.py
```

### 5. Run the Application
```bash
python app.py
```

## 🚀 API Endpoints

### Core Features (Implemented)
- **Prices**: `/prices` - Commodity price sharing and aggregation
  - `GET /prices/` - List price reports (with filters: `?commodity=maize&region=kiambu&agg=avg&days=7`)
  - `POST /prices/` - Submit new price report
- **Tips**: `/tips` - Agronomy tips and advice
  - `GET /tips/` - List tips (with filters: `?crop=maize&region=kiambu`)
  - `POST /tips/` - Create new tip
- **Users**: `/users` - User management
  - `GET /users/` - List users
  - `GET /users/{id}` - Get specific user
- **Marketplace**: `/marketplace` - Product listings
  - `GET /marketplace/` - List products
  - `GET /marketplace/{id}` - Get specific product
- **Reminders**: `/reminders` - Agricultural reminders
  - `GET /reminders/` - List reminders
  - `GET /reminders/{id}` - Get specific reminder

### Planned Features
- **Auth**: `/auth/login`, `/auth/register` - Authentication (JWT)
- **SMS Alerts**: Real-time price alerts via SMS
- **Predictive Analytics**: AI-powered planting/harvest timing
- **Escrow Marketplace**: Verified buyer-seller transactions

## 🔧 Configuration

Update `config.py` or set environment variables to customize:
- Database connection
- Secret keys
- Server settings

## 📁 Project Structure

```
AgriConnect/
├── app.py              # Main Flask application
├── config.py           # Database and app configuration
├── init_db.py          # Database initialization script
├── requirements.txt    # Python dependencies
├── env_template.txt    # Environment variables template
├── models/             # Database models
│   ├── __init__.py     # Database instance and model exports
│   ├── user.py         # User model
│   ├── commodity.py    # Commodity model
│   ├── region.py       # Region model
│   ├── price_report.py # Price report model
│   ├── tip.py          # Tip model
│   ├── marketplace.py  # Product model
│   └── reminder.py     # Reminder model
└── routes/             # API endpoints
    ├── __init__.py     # Blueprint definitions
    ├── users.py        # User endpoints
    ├── prices.py       # Price sharing endpoints
    ├── tips.py         # Tips endpoints
    ├── marketplace.py  # Marketplace endpoints
    ├── reminders.py    # Reminders endpoints
    └── auth.py         # Authentication endpoints
```

## 🎯 Project Vision

**Problem**: Small-scale farmers lack good market info and expert advice → leading to losses and food waste.

**Solution**: A platform where farmers can:
- Share and browse commodity prices (free)
- Access free agronomy tips
- Premium features: SMS alerts, personalized advisory, predictive analytics, verified marketplace

**Why it works**: Farmers in Kenya/Africa are underserved with digital solutions. Strong SDG 2 fit (reduces hunger by improving productivity + market access).

## 🧪 Testing the API

### Test Price Endpoints
```bash
# Get all prices
curl http://localhost:5000/prices/

# Get average maize prices in Kiambu (last 7 days)
curl "http://localhost:5000/prices/?commodity=maize&region=Kiambu&agg=avg&days=7"

# Submit new price
curl -X POST http://localhost:5000/prices/ \
  -H "Content-Type: application/json" \
  -d '{"commodity":"maize","region":"Kiambu","price":45.5,"unit":"kg","market_name":"Githurai"}'
```

### Test Tips Endpoints
```bash
# Get all tips
curl http://localhost:5000/tips/

# Get maize tips for Kiambu
curl "http://localhost:5000/tips/?crop=maize&region=Kiambu"

# Create new tip
curl -X POST http://localhost:5000/tips/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Watering Schedule","content":"Water maize in the morning for best results","crop":"maize","region":"Kiambu"}'
```

