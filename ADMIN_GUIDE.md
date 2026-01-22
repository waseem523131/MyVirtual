# دليل الإدارة - كيفية تعيين الأدمن

## كيف يعرف النظام نوع المستخدم؟

### 1. المستخدم العادي (User)
- **افتراضياً**: جميع المستخدمين الجدد عند التسجيل يكونون مستخدمين عاديين
- `is_staff = False`
- `is_superuser = False`
- يتم توجيههم إلى `/dashboard/` بعد تسجيل الدخول

### 2. المدير/الأدمن (Admin/Staff)
- `is_staff = True`
- يتم توجيههم إلى `/admin-panel/` بعد تسجيل الدخول
- يمكنهم الوصول إلى Django Admin على `/admin/`

## كيفية تعيين مستخدم كأدمن:

### الطريقة 1: من Django Admin
1. سجل دخول كـ superuser
2. اذهب إلى `/admin/`
3. ابحث عن المستخدم في قسم "App" > "Custom users"
4. افتح المستخدم
5. فعّل خيار "Staff status" (is_staff)
6. احفظ

### الطريقة 2: من Shell
```python
python manage.py shell

from App.models import CustomUser

# البحث عن المستخدم
user = CustomUser.objects.get(email='user@example.com')

# تعيينه كأدمن
user.is_staff = True
user.save()
```

### الطريقة 3: من الكود (للأغراض التطويرية فقط)
```python
user.is_staff = True
user.save()
```

## ملاحظات مهمة:
- ✅ جميع المستخدمين الجدد يكونون مستخدمين عاديين تلقائياً
- ✅ فقط المستخدمون الذين لديهم `is_staff=True` يمكنهم الوصول إلى لوحة الإدارة
- ✅ Django Admin محمي تلقائياً ويطلب `is_staff=True`
- ✅ النظام يتحقق من الصلاحيات في كل View




