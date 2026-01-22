from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from .models import Product, Category, Order, OrderItem, CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
	list_display = ('username', 'email', 'phone_number', 'first_name', 'last_name', 'is_verified', 'is_staff', 'is_active', 'date_joined')
	list_filter = ('is_verified', 'is_staff', 'is_active', 'date_joined')
	search_fields = ('username', 'email', 'phone_number', 'first_name', 'last_name')
	ordering = ('-date_joined',)
	
	fieldsets = UserAdmin.fieldsets + (
		('معلومات إضافية', {
			'fields': ('phone_number', 'date_of_birth', 'is_verified')
		}),
	)
	
	add_fieldsets = UserAdmin.add_fieldsets + (
		('معلومات إضافية', {
			'fields': ('phone_number', 'date_of_birth', 'email', 'first_name', 'last_name')
		}),
	)


# تسجيل Category مع تخصيص متقدم
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
	"""
	لوحة التحكم لإدارة التصنيفات
	تتيح:
	- إضافة/تعديل/حذف التصنيفات
	- رفع صور للتصنيفات
	- معاينة الصور
	- تفعيل/تعطيل التصنيفات
	"""
	list_display = ('name', 'category_image_preview', 'slug', 'product_count', 'is_active')
	list_filter = ('is_active',)
	search_fields = ('name', 'slug', 'description')
	prepopulated_fields = {'slug': ('name',)}
	ordering = ('name',)
	readonly_fields = ('category_image_preview', 'product_count')
	
	fieldsets = (
		('معلومات أساسية', {
			'fields': ('name', 'slug', 'description'),
			'description': 'أدخل معلومات التصنيف الأساسية'
		}),
		('الصورة', {
			'fields': ('image', 'category_image_preview'),
			'description': 'رفع صورة للتصنيف (اختيارية)'
		}),
		('الحالة', {
			'fields': ('is_active',),
			'description': 'حدد ما إذا كان التصنيف مفعل'
		}),
	)
	
	# السماح بالإضافة والتعديل والحذف
	actions = ['make_active', 'make_inactive']
	
	def make_active(self, request, queryset):
		queryset.update(is_active=True)
	make_active.short_description = "تفعيل التصنيفات المحددة"
	
	def make_inactive(self, request, queryset):
		queryset.update(is_active=False)
	make_inactive.short_description = "تعطيل التصنيفات المحددة"
	
	def category_image_preview(self, obj):
		"""معاينة صورة التصنيف"""
		if obj.image:
			return format_html(
				'<img src="{}" width="150" height="150" style="border-radius: 8px; object-fit: cover; border: 2px solid #ddd;" />',
				obj.image.url
			)
		return format_html('<span style="color: #999; font-size: 12px;">لم يتم رفع صورة</span>')
	category_image_preview.short_description = 'معاينة الصورة'
	category_image_preview.allow_tags = True
	
	def product_count(self, obj):
		"""عرض عدد المنتجات في التصنيف"""
		count = obj.products.count()
		return format_html(
			'<span style="background-color: #28a745; color: white; padding: 5px 10px; border-radius: 4px; font-weight: bold;">{} منتج</span>',
			count
		)
	product_count.short_description = 'عدد المنتجات'


# تسجيل Product مع تخصيص متقدم
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
	"""
	لوحة التحكم لإدارة المنتجات
	تتيح:
	- إضافة/تعديل/حذف المنتجات
	- رفع صور المنتجات
	- معاينة الصور
	- تصفية المنتجات حسب التصنيف والقسم
	"""
	list_display = ('name', 'product_image_preview', 'category', 'section', 'price', 'created')
	list_filter = ('section', 'category', 'created')
	search_fields = ('name', 'specs', 'category__name')
	ordering = ('-created',)
	readonly_fields = ('product_image_preview', 'created', 'updated')
	
	fieldsets = (
		('معلومات أساسية', {
			'fields': ('name', 'category', 'section', 'price', 'badge')
		}),
		('الصورة', {
			'fields': ('image', 'product_image_preview'),
			'classes': ('collapse',),
			'description': 'رفع صورة المنتج'
		}),
		('المواصفات والتفاصيل', {
			'fields': ('specs',),
		}),
		('معلومات النظام', {
			'fields': ('created', 'updated'),
			'classes': ('collapse',)
		}),
	)
	
	def product_image_preview(self, obj):
		"""معاينة صورة المنتج"""
		if obj.image:
			return format_html(
				'<img src="{}" width="100" height="100" style="border-radius: 8px; object-fit: cover;" />',
				obj.image.url
			)
		return format_html('<span style="color: #999;">لا توجد صورة</span>')
	product_image_preview.short_description = 'معاينة الصورة'


# تسجيل OrderItem كـ inline داخل Order
class OrderItemInline(admin.TabularInline):
	model = OrderItem
	extra = 0
	readonly_fields = ('product', 'quantity', 'price')
	can_delete = False


# تسجيل Order
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ('id', 'user', 'status', 'total_price', 'created_at', 'updated_at')
	list_filter = ('status', 'created_at', 'updated_at')
	search_fields = ('id', 'user__username', 'user__email', 'user__phone_number')
	readonly_fields = ('created_at', 'updated_at')
	inlines = [OrderItemInline]
	ordering = ('-created_at',)
	
	fieldsets = (
		('معلومات الطلب', {
			'fields': ('user', 'status', 'total_price')
		}),
		('التواريخ', {
			'fields': ('created_at', 'updated_at')
		}),
	)