from django.urls import path
from . import views

urlpatterns = [
    # الصفحات العامة (متاحة للجميع)
    path('', views.index, name='index'),
    path('about', views.about, name='about'),
    path('category/<slug:category_slug>/', views.category_view, name='category'),
    path('phone', views.phone, name='phone'),
    path('computer', views.computer, name='computer'),
    path('houre', views.houre, name='houre'),
    path('contcat', views.contcat, name='contcat'),
    path('head', views.head, name='head'),
    
    # المصادقة
    path('login', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # صفحات المستخدم العادي (تحتاج login_required)
    path('dashboard/', views.user_dashboard, name='user_dashboard'),
    path('profile', views.profile, name='profile'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    
    # صفحات الأدمن (تحتاج staff_member_required)
    path('admin-panel/', views.admin_panel, name='admin_panel'),
    path('admin-panel/add-product/', views.add_product, name='add_product'),
]
