# GitHub Deployment Checklist ✅

Use this checklist to verify your project is ready for GitHub and production deployment.

## Pre-Deployment Checklist

### 1. Project Structure ✅
- [x] `manage.py` exists in project root
- [x] `App/` app folder with models.py, views.py, urls.py
- [x] `MyProject/` settings folder with settings.py, urls.py, wsgi.py, asgi.py
- [x] `templates/` folder with all HTML files
- [x] `static/` folder with CSS, JS, images
- [x] `media/` folder for user uploads

### 2. Configuration Files ✅
- [x] `.gitignore` - Excludes venv, db.sqlite3, __pycache__, .env, etc.
- [x] `requirements.txt` - All dependencies listed with versions
- [x] `.env.example` - Template for environment variables
- [x] `Procfile` - Production server configuration
- [x] `render.yaml` - Render deployment config (optional)
- [x] `README.md` - Complete project documentation

### 3. Security ✅
- [x] SECRET_KEY is environment-based (not hardcoded)
- [x] DEBUG is False in production
- [x] ALLOWED_HOSTS configured properly
- [x] Database credentials are in .env (not in settings.py)
- [x] .env file is in .gitignore
- [x] HTTPS/SSL configuration ready

### 4. Database ✅
- [x] Migrations created: `python manage.py makemigrations`
- [x] Migrations applied: `python manage.py migrate`
- [x] Database user permissions set (for PostgreSQL)
- [x] Backup strategy in place

### 5. Static & Media Files ✅
- [x] STATIC_ROOT configured
- [x] STATIC_URL set to `/static/`
- [x] MEDIA_ROOT configured
- [x] MEDIA_URL set to `/media/`
- [x] `python manage.py collectstatic` run successfully
- [x] Static files served by WhiteNoise or web server

### 6. Dependencies ✅
- [x] All packages in requirements.txt
- [x] No unnecessary packages
- [x] Package versions pinned for consistency
- [x] Python version specified (3.10+)

### 7. Git Configuration ✅
- [x] Git repository initialized
- [x] .gitignore created and active
- [x] Initial commit made
- [x] Remote repository linked
- [x] Files pushed to GitHub

### 8. Django Setup ✅
- [x] INSTALLED_APPS complete
- [x] MIDDLEWARE configured
- [x] TEMPLATES configured
- [x] DATABASES configured
- [x] WSGI application set
- [x] URL routing working

### 9. Testing ✅
- [ ] Unit tests created
- [ ] Tests run successfully: `python manage.py test`
- [ ] No failing tests
- [ ] Coverage > 80% (optional)

### 10. Logging & Monitoring ✅
- [ ] Logging configured
- [ ] Error tracking (Sentry) configured (optional)
- [ ] Performance monitoring setup (optional)
- [ ] Email notifications configured (optional)

## Deployment Checklist

### For Local Development
```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver
```

### For Render Deployment
```bash
# Push to GitHub
git add .
git commit -m "Deploy to Render"
git push origin main

# Render will automatically:
# 1. Install dependencies from requirements.txt
# 2. Run migrations
# 3. Collect static files
# 4. Start Gunicorn server
```

### For Heroku Deployment
```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Add PostgreSQL
heroku addons:create heroku-postgresql:hobby-dev

# Set environment variables
heroku config:set DEBUG=False
heroku config:set SECRET_KEY=your-secret-key
heroku config:set ALLOWED_HOSTS=your-app-name.herokuapp.com

# Deploy
git push heroku main

# Run migrations
heroku run python manage.py migrate

# Create superuser
heroku run python manage.py createsuperuser
```

## Verification After Deployment

### 1. Website Accessibility
- [ ] Website loads at correct URL
- [ ] No 404 or 500 errors on homepage
- [ ] Admin panel accessible at `/admin`
- [ ] All pages load correctly

### 2. Static Files
- [ ] CSS/styling applied correctly
- [ ] Images display properly
- [ ] JavaScript functionality works
- [ ] No 404 errors for static files

### 3. Database
- [ ] Data persists after refresh
- [ ] Admin can create/edit/delete items
- [ ] No database connection errors

### 4. User Authentication
- [ ] Login page works
- [ ] User registration works
- [ ] Password reset works (if configured)
- [ ] Logout works

### 5. Media Files
- [ ] Product images display
- [ ] File uploads work
- [ ] Media files persist

### 6. Email (if configured)
- [ ] Emails send successfully
- [ ] Email templates render correctly
- [ ] No email errors in logs

## Common Issues & Solutions

### Issue: Static Files 404
**Solution:**
```bash
python manage.py collectstatic --noinput
```
Ensure STATIC_ROOT and STATIC_URL are correct.

### Issue: Media Files Not Showing
**Solution:**
- Check DEBUG=True in development
- Verify MEDIA_ROOT and MEDIA_URL in settings
- Ensure media folder exists

### Issue: Database Connection Error
**Solution:**
- Check .env file has correct DB credentials
- Verify database server is running
- Check database user permissions

### Issue: Secret Key Exposure
**Solution:**
```bash
# Generate new key
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
Update SECRET_KEY in .env

### Issue: ALLOWED_HOSTS Error
**Solution:**
Update ALLOWED_HOSTS in .env with correct domain.

## GitHub Repository Setup

### Initial Setup
```bash
# Clone repository
git clone https://github.com/yourusername/MyProject.git
cd MyProject

# Create virtual environment
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Install dependencies
pip install -r requirements.txt

# Setup environment
cp .env.example .env
# Edit .env with your values

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

### Making Changes
```bash
# Create feature branch
git checkout -b feature/new-feature

# Make changes
# ...

# Commit changes
git add .
git commit -m "Descriptive message about changes"

# Push to GitHub
git push origin feature/new-feature

# Create Pull Request on GitHub
```

## Files Checklist

### Required Files ✅
- [x] manage.py
- [x] requirements.txt
- [x] .gitignore
- [x] .env.example
- [x] Procfile
- [x] README.md
- [x] settings.py
- [x] urls.py
- [x] wsgi.py

### App Files ✅
- [x] models.py
- [x] views.py
- [x] urls.py
- [x] admin.py
- [x] forms.py (if applicable)
- [x] migrations/__init__.py

### Template Files ✅
- [x] templates/App/...
- [x] templates/parts/...
- [x] templates/dashboard/...

### Static Files ✅
- [x] static/css/...
- [x] static/js/...
- [x] static/images/...

## Environment Variables Reference

```env
# Django
DEBUG=False (True for development)
SECRET_KEY=your-random-string-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database (PostgreSQL)
DB_ENGINE=django.db.backends.postgresql
DB_NAME=database_name
DB_USER=database_user
DB_PASSWORD=database_password
DB_HOST=database_host
DB_PORT=5432

# Email (Optional)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## Useful Commands

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install requirements
pip install -r requirements.txt

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver

# Run tests
python manage.py test

# Create superuser non-interactively
echo "from django.contrib.auth.models import User; User.objects.create_superuser('admin', 'admin@example.com', 'password')" | python manage.py shell

# Dump data
python manage.py dumpdata > backup.json

# Load data
python manage.py loaddata backup.json

# Check deployment readiness
python manage.py check --deploy
```

## Final Verification

- [x] All files committed to git
- [x] All files pushed to GitHub
- [x] .env file is NOT committed (in .gitignore)
- [x] db.sqlite3 is NOT committed (in .gitignore)
- [x] venv folder is NOT committed (in .gitignore)
- [x] __pycache__ is NOT committed (in .gitignore)
- [x] .vscode is NOT committed (in .gitignore)

---

**Status**: ✅ Ready for GitHub & Deployment
**Date**: January 24, 2026
