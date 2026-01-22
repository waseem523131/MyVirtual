from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    """نموذج مستخدم مخصص يرث من AbstractUser"""
    email = models.EmailField(max_length=254, unique=True)
    first_name = models.CharField(max_length=30, blank=True)
    last_name = models.CharField(max_length=30, blank=True)
    phone_number = models.CharField( max_length=20, blank=True, null=False, unique=True,)
    date_of_birth = models.DateField(null=True, blank=True)
    is_verified = models.BooleanField(default=False)  
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

# تسجيل الدحول 
    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = [ "email","username"]  
    
 #حفي البروفايل
    def __str__(self):
        return self.email

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_short_name(self):
        return self.first_name



class Category(models.Model):
    """
    تصنيفات المنتجات (موبايلات، سماعات، كمبيوترات، إلخ)
    
    الحقول:
    - name: اسم التصنيف
    - slug: رابط فريد للتصنيف (مثل: 'phones', 'computers')
    - description: وصف التصنيف
    - image: صورة التصنيف لعرضها في الصفحة الرئيسية
    - created_at: وقت الإنشاء (تلقائي)
    - updated_at: وقت التعديل الأخير (تلقائي)
    - is_active: لتفعيل/تعطيل التصنيف
    """
    name = models.CharField(
        max_length=100, 
        unique=True,
        help_text="اسم التصنيف مثل: الهواتف، السماعات"
    )
    slug = models.SlugField(
        max_length=120, 
        unique=True,
        help_text="رابط التصنيف (يتم إنشاؤه تلقائياً من الاسم)"
    )    
    description = models.TextField(
        blank=True, 
        null=True,
        help_text="وصف اختياري للتصنيف"
    )
    image = models.ImageField(
        upload_to='categories/',
        blank=True,
        null=True,
        help_text="صورة التصنيف (اختيارية)"
    )
    is_active = models.BooleanField(
        default=True,
        help_text="هل التصنيف نشط ومرئي في الموقع؟"
    )
    created_at = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "التصنيف"
        verbose_name_plural = "التصنيفات"
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['is_active']),
        ]

    def __str__(self):
        return self.name


class Product(models.Model):
    SECTION_PHONE = "phone"
    SECTION_HOURE = "houre"
    SECTION_COMPUTER = "computer"
    SECTION_HEAD = "head"

    SECTION_CHOICES = [
        (SECTION_PHONE, "Phone"),
        (SECTION_HOURE, "Houre"),
        (SECTION_COMPUTER, "Computer"),
        (SECTION_HEAD, "Head"),
    ]



    name = models.CharField(max_length=200)
    section = models.CharField( max_length=20, choices=SECTION_CHOICES, default=SECTION_PHONE, )
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,  
        related_name="products",
    )
    badge = models.CharField(max_length=50, blank=True, null=True)
    specs = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return self.name
    
    
class Order(models.Model):
    STATUS_PENDING = "pending"
    STATUS_PAID = "paid"
    STATUS_SHIPPED = "shipped"
    STATUS_COMPLETED = "completed"
    STATUS_CANCELED = "canceled"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_PAID, "Paid"),
        (STATUS_SHIPPED, "Shipped"),
        (STATUS_COMPLETED, "Completed"),
        (STATUS_CANCELED, "Canceled"),
    ]

    user = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name="orders",
    )  
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return f"Order #{self.id} - {self.user}"


class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="order_items",
    )
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="سعر المنتج وقت الشراء",
    )

    def __str__(self):
        return f"{self.product.name} x {self.quantity}"