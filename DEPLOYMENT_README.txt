# Django Deployment Configuration Guide

## Quick Start Environment Variables

Add these to your hosting platform's environment settings:

```
DEBUG=False
SECRET_KEY=[generate a new 50+ character random string]
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com,yourapp.onrender.com
```

### How to Generate a New SECRET_KEY

Option 1 - Using Python:
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

Option 2 - Using Online Generator:
Visit: https://djecrety.ir/

Then copy the generated key and set it as SECRET_KEY environment variable.

---

## Build & Start Commands

### Render.com:
**Build Command:**
```
pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput
```

**Start Command:**
```
gunicorn MyProject.wsgi:application
```

### PythonAnywhere:
Follow the deployment guide for PythonAnywhere-specific instructions.

### Heroku:
```
heroku create your-app-name
git push heroku main
```

---

## Important Files in This Directory

- `Procfile` - Tells Render/Heroku how to start the application
- `runtime.txt` - Specifies Python 3.11 version
- `requirements.txt` - All Python packages needed
- `manage.py` - Django command-line utility
- `DEPLOYMENT_GUIDE.md` - Detailed step-by-step guide

---

## After Deployment

1. Run migrations: `python manage.py migrate`
2. Collect static files: `python manage.py collectstatic --noinput`
3. Create superuser: `python manage.py createsuperuser`
4. Visit your app and test

---

If you have any issues, refer to `DEPLOYMENT_GUIDE.md` in the parent directory.
