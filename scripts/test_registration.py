import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE','MyProject.settings')
import django
django.setup()
from App.forms import CustomUserCreationForm
from django.contrib.auth import get_user_model
User = get_user_model()
# ensure unique test username
username = 'regtest_user'
email = 'regtest_user@example.com'
if User.objects.filter(username=username).exists():
    User.objects.filter(username=username).delete()

form = CustomUserCreationForm(data={'username':username,'email':email,'password1':'StrongPass!234','password2':'StrongPass!234'})
print('is_valid', form.is_valid())
print('errors', form.errors.as_json())
if form.is_valid():
    user = form.save()
    print('saved user id', user.id)
    print('password field', user.password[:20])
    print('is usable', user.has_usable_password())
else:
    print('not saved')