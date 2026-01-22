import os, sys
# ensure project root is on sys.path
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
os.environ.setdefault('DJANGO_SETTINGS_MODULE','MyProject.settings')
import django
django.setup()
from django.contrib.auth import get_user_model
User = get_user_model()

USERNAME = 'admin'
EMAIL = 'admin@example.com'
PASSWORD = 'AdminPass123!'

if User.objects.filter(username=USERNAME).exists():
    print('Superuser already exists:', USERNAME)
else:
    User.objects.create_superuser(username=USERNAME, email=EMAIL, password=PASSWORD)
    print('Created superuser:', USERNAME)
    print('Credentials -> username:', USERNAME, ' password:', PASSWORD)
