from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import get_user_model

User = get_user_model() 

class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField( max_length=30, required=True, widget=forms.TextInput(attrs={ "class": "input", "placeholder": " ","autocomplete": "off",}))

    last_name = forms.CharField( max_length=30, required=True,  widget=forms.TextInput(attrs={"class": "input", "placeholder": " ","autocomplete": "off",}))
    
    email = forms.EmailField( required=True, widget=forms.EmailInput(attrs={"class": "input", "placeholder": " ", "autocomplete": "off",}))
    
    phone_number = forms.CharField( max_length=20, required=True, widget=forms.TextInput(attrs={ "class": "input" , "placeholder": " ", "autocomplete": "off",}), label="رقم الهاتف")
    
    date_of_birth = forms.DateField( required=True, widget=forms.DateInput(attrs={ "class": "input", "placeholder": "YYYY-MM-DD", "autocomplete": "off", "type": "date"}), label="تاريخ الميلاد")

    class Meta:
        model = User
        fields = ("username", "first_name", "last_name", "email", "phone_number",  "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.error_messages['password_mismatch'] = 'كلمتا المرور غير متطابقتين.'
        self.error_messages['duplicate_username'] = 'اسم المستخدم هذا مستخدم بالفعل.'
        self.error_messages['password_too_similar'] = 'كلمة المرور تشبه اسم المستخدم أو معلوماتك الشخصية.'
        self.error_messages['password_too_short'] = 'كلمة المرور قصيرة جدًا، يجب أن تحتوي على 8 أحرف على الأقل.'
        self.error_messages['password_too_common'] = 'كلمة المرور شائعة جدًا، اختر كلمة مرور أكثر أمانًا.'
        self.error_messages['password_entirely_numeric'] = 'كلمة المرور لا يمكن أن تكون أرقامًا فقط.'

        for name, field in self.fields.items():
            field.widget.attrs.update({
                "class": "input",
                "placeholder": " ",
                "autocomplete": "off",
            })

        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''
        
        # تخصيص labels
        self.fields['username'].label = 'اسم المستخدم'
        self.fields['username'].widget.attrs.update({"class": "input", "placeholder": " ", "autocomplete": "off"})

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError('اسم المستخدم مستخدم مسبقًا')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('البريد الإلكتروني مستخدم مسبقاً')
        return email

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')
        if phone_number and User.objects.filter(phone_number=phone_number).exists():
            raise forms.ValidationError('رقم الهاتف مستخدم مسبقاً')
        return phone_number

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data.get('first_name', '')
        user.last_name = self.cleaned_data.get('last_name', '')
        user.email = self.cleaned_data.get('email', '')
        phone_number = self.cleaned_data.get('phone_number', '')
        if phone_number:
            user.phone_number = phone_number
        user.date_of_birth = self.cleaned_data.get('date_of_birth', None)
        # جميع المستخدمين الجدد يكونون مستخدمين عاديين (is_staff=False)
        user.is_staff = False
        user.is_superuser = False
        if commit:
            user.save()
        return user


class EmailOrUsernameAuthenticationForm(AuthenticationForm):
    username = forms.CharField(
        label='البريد الإلكتروني أو اسم المستخدم',
        widget=forms.TextInput(attrs={
            'class': 'input',
            'placeholder': ' ',
            'autocomplete': 'off',
        })
    )
    password = forms.CharField(
        label='كلمة المرور',
        widget=forms.PasswordInput(attrs={
            'class': 'input',
            'placeholder': ' ',
            'autocomplete': 'off',
        })
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # تخصيص رسائل الخ   طأ
        self.error_messages['invalid_login'] = 'اسم المستخدم أو البريد الإلكتروني أو كلمة المرور غير صحيحة.'
        self.error_messages['inactive'] = 'هذا الحساب غير نشط حالياً.'
        self.error_messages['required'] = 'هذا الحقل مطلوب.'

def clean(self):
    username_or_email = self.cleaned_data.get('username')

    if username_or_email and '@' not in username_or_email:
        user = User.objects.filter(username__iexact=username_or_email).first()
        if user:
            self.cleaned_data['username'] = user.email

    return super().clean()




from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "section",
            "category",
            "badge",
            "specs",
            "price",
            "image",
        ]

