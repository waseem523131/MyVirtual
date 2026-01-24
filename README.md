# ALwaseem Store - Django E-Commerce Project

A modern e-commerce platform built with Django 5.2, featuring product management, shopping cart, user authentication, and order management.

## 🎯 Features

- **User Authentication**: Custom user model with email and phone verification
- **Product Management**: Categories, products with images, specs, and pricing
- **Shopping Cart**: Session-based cart system
- **Order Management**: Order tracking and status management
- **Responsive Design**: Mobile-friendly interface with Arabic language support
- **Admin Dashboard**: Django admin interface for management

## 📋 Requirements

- Python 3.10+
- PostgreSQL (for production)
- SQLite (for development)
- pip

## 🚀 Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/MyProject.git
cd MyProject
```

### 2. Create Virtual Environment

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Environment Configuration

Create a `.env` file in the project root by copying `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your configuration:

**For Development (SQLite):**
```env
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1
```

**For Production (PostgreSQL):**
```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DB_ENGINE=django.db.backends.postgresql
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=your_database_host
DB_PORT=5432
```

### 5. Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser

```bash
python manage.py createsuperuser
```

### 7. Load Static Files

```bash
python manage.py collectstatic --noinput
```

### 8. Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## 📁 Project Structure

```
MyProject/
├── App/                          # Main Django app
│   ├── migrations/              # Database migrations
│   ├── models.py                # Database models
│   ├── views.py                 # View functions
│   ├── urls.py                  # App URL routes
│   ├── forms.py                 # Django forms
│   └── admin.py                 # Admin configuration
├── MyProject/                   # Project settings
│   ├── settings.py              # Django settings
│   ├── urls.py                  # Main URL router
│   ├── wsgi.py                  # WSGI configuration
│   └── asgi.py                  # ASGI configuration
├── templates/                   # HTML templates
│   ├── App/                     # App-specific templates
│   ├── parts/                   # Reusable template parts
│   ├── dashboard/               # Dashboard templates
│   └── sidebar.html             # Base template
├── static/                      # Static files
│   ├── css/                     # Stylesheets
│   ├── js/                      # JavaScript files
│   └── images/                  # Static images
├── media/                       # User uploaded files
│   ├── products/                # Product images
│   └── categories/              # Category images
├── scripts/                     # Utility scripts
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment template
├── Procfile                     # Production configuration
├── render.yaml                  # Render deployment config
└── README.md                    # This file
```

## 🔐 Security Notes

### Important Security Considerations:

1. **Never commit `.env` file** - It contains sensitive information
2. **Use strong SECRET_KEY** - Generate a new one for production
3. **Set DEBUG=False in production** - Prevents information leakage
4. **Use HTTPS only** - Configure SSL certificates
5. **Keep dependencies updated** - Run `pip install --upgrade -r requirements.txt`

### Generate a New Secret Key:

```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

## 🗄️ Database

### Development (SQLite)
Default configuration - no setup needed. Database file: `db.sqlite3`

### Production (PostgreSQL)

1. Install PostgreSQL
2. Create database and user:
```sql
CREATE DATABASE myproject_db;
CREATE USER myproject_user WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE myproject_db TO myproject_user;
```

3. Update `.env` with database credentials

## 📦 Deployment

### Deploy to Render

1. Create account at [render.com](https://render.com)
2. Connect your GitHub repository
3. Create PostgreSQL service
4. Create Web Service with:
   - Build command: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - Start command: `gunicorn MyProject.wsgi`
5. Add environment variables from `.env`

### Deploy to Heroku

```bash
heroku create your-app-name
heroku addons:create heroku-postgresql:hobby-dev
git push heroku main
heroku run python manage.py migrate
heroku run python manage.py createsuperuser
```

### Deploy to PythonAnywhere

1. Upload files to PythonAnywhere
2. Create virtual environment
3. Configure WSGI file
4. Add environment variables in Web tab
5. Reload the web app

## 🧪 Testing

Run tests with:

```bash
python manage.py test
```

Run tests for specific app:

```bash
python manage.py test App
```

## 👥 User Roles

- **CustomUser**: Custom user model extending Django's AbstractUser
  - Fields: email, first_name, last_name, phone_number, date_of_birth, is_verified
  - Authentication via phone_number or email

## 🛒 API Endpoints

### Products
- `GET /phone` - View phones
- `GET /computer` - View computers
- `GET /houre` - View headphones
- `GET /head` - View speakers

### Cart
- `POST /add_to_cart/<product_id>` - Add item to cart
- `POST /remove_from_cart/<product_id>` - Remove item from cart
- `GET /cart/` - View shopping cart

### User
- `GET /login` - Login/register page
- `GET /profile` - User profile (login required)
- `GET /logout` - Logout user

### Contact
- `POST /contcat` - Send contact/feedback

## 🐛 Troubleshooting

### Images Not Displaying
- Ensure `DEBUG=True` for development
- Run `python manage.py collectstatic` for production
- Check MEDIA_URL and MEDIA_ROOT in settings

### Database Errors
- Run migrations: `python manage.py migrate`
- Check database connection in `.env`
- Ensure database user has proper permissions

### Static Files 404
- Run `python manage.py collectstatic --noinput`
- Check STATIC_ROOT and STATIC_URL in settings

### Template Not Found
- Verify templates folder path in TEMPLATES settings
- Check app name in INSTALLED_APPS

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 👨‍💻 Authors

- M. Waseem Ayesh

## 📞 Support

For issues and questions, please open an issue on GitHub.

## 🔄 Git Workflow

### Clone and Setup:
```bash
git clone <repository_url>
cd MyProject
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Making Changes:
```bash
git checkout -b feature/your-feature-name
# Make your changes
git add .
git commit -m "Descriptive commit message"
git push origin feature/your-feature-name
```

### Pull Requests:
Submit a pull request from your feature branch to `main` branch.

## 📚 Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Gunicorn Documentation](https://docs.gunicorn.org/)
- [WhiteNoise Documentation](http://whitenoise.evans.io/)

---

**Last Updated**: January 24, 2026
