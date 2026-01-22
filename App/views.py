from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Order, Category
from django.urls import reverse
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from .forms import CustomUserCreationForm
from django.db import IntegrityError
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Q


def index(request):
    """
    الصفحة الرئيسية - عرض جميع التصنيفات النشطة مع صورها
    
    Context:
    - categories: جميع التصنيفات النشطة
    - featured_products: آخر المنتجات المضافة
    """
    # إضافة رسالة ترحيب
    if 'welcome_shown' not in request.session:
        messages.info(request, '👋 مرحباً بك في متجر الوسيم - ALwaseem Store')
        request.session['welcome_shown'] = True
    
    categories = Category.objects.filter(is_active=True)
    featured_products = Product.objects.all().order_by('-created')[:4]
    
    context = {
        'categories': categories,
        'featured_products': featured_products,
    }
    return render(request, 'App/index.html', context)

def category_view(request, category_slug):
    """
    عرض المنتجات حسب الفئة المختارة
    
    Args:
        category_slug: slug الفئة المراد عرض منتجاتها
    """
    category = get_object_or_404(Category, slug=category_slug, is_active=True)
    products = Product.objects.filter(category=category)
    
    search_query = request.GET.get('q', '').strip()
    if search_query:
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(specs__icontains=search_query)
        )
    
    context = {
        'category': category,
        'products': products,
        'search_query': search_query,
    }
    return render(request, 'App/category.html', context)

def about(request):
    return render(request, 'App/about.html')

def phone(request):
    products = Product.objects.filter(section=Product.SECTION_PHONE)
     
    search_query = request.GET.get('q', '').strip()
    if search_query:
         products = products.filter(
            Q(name__icontains=search_query) | 
            Q(specs__icontains=search_query)
        )
    
    return render(request, 'App/phone.html', {'products': products, 'search_query': search_query})


def computer(request):
    products = Product.objects.filter(section=Product.SECTION_COMPUTER)
    
    search_query = request.GET.get('q', '').strip()
    if search_query:

        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(specs__icontains=search_query)
        )
    
    return render(request, 'App/computer.html', {'products': products, 'search_query': search_query})


def houre(request):
    products = Product.objects.filter(section=Product.SECTION_HOURE)
    
    search_query = request.GET.get('q', '').strip()
    if search_query:
      
        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(specs__icontains=search_query)
        )
    
    return render(request, 'App/houre.html', {'products': products, 'search_query': search_query})


def contcat(request):
    if request.method == 'POST':
        suggestion = request.POST.get('suggestion', '').strip()
        if not suggestion:
            messages.error(request, 'يرجى كتابة اقتراح قبل الإرسال')
        else:
  
            messages.success(request, 'شكراً لك! تم استلام اقتراحك بنجاح.')
            return redirect(reverse('contcat'))
    return render(request, 'App/contcat.html')


def head(request):
    products = Product.objects.filter(section=Product.SECTION_HEAD)
    
    
    search_query = request.GET.get('q', '').strip()
    if search_query:

        products = products.filter(
            Q(name__icontains=search_query) | 
            Q(specs__icontains=search_query)
        )
    
    return render(request, 'App/head.html', {'products': products, 'search_query': search_query})


@login_required(login_url='/login/')
def profile(request):
    """صفحة الملف الشخصي - تحتاج تسجيل دخول"""
    return render(request, 'App/profile.html', {'user': request.user})


@login_required(login_url='/login/')
def user_dashboard(request):
    """لوحة تحكم المستخدم العادي"""
    # منع الأدمن من الوصول إلى لوحة المستخدم العادي (التحويل إلى لوحة الأدمن)
    if request.user.is_staff:
        return redirect('admin_panel')
    
    # إحصائيات المستخدم
    user_orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    total_orders = Order.objects.filter(user=request.user).count()
    
    context = {
        'user': request.user,
        'recent_orders': user_orders,
        'total_orders': total_orders,
    }
    return render(request, 'App/user_dashboard.html', context)


def register(request):
    """
    صفحة التسجيل - جميع المستخدمين الجدد يكونون مستخدمين عاديين (is_staff=False)
    الأدمن يتم تعيينه من Django Admin فقط
    """
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                # حفظ المستخدم (is_staff=False افتراضياً - مستخدم عادي)
                user = form.save()
                messages.success(request, 'تم إنشاء حسابك بنجاح! يمكنك الآن تسجيل الدخول.')
                return redirect('login')
            except IntegrityError:
                messages.error(request, 'خطأ في قاعدة البيانات أثناء إنشاء الحساب — ربما البريد الإلكتروني أو اسم المستخدم أو رقم الهاتف مستخدم من قبل.')
        else:
            # عرض أخطاء النموذج
            for field, errors in form.errors.items():
                for err in errors:
                    if field == '__all__' or field == 'non_field_errors':
                        messages.error(request, err)
                    else:
                        label = form.fields[field].label if field in form.fields else field
                        messages.error(request, f"{label}: {err}")
    else:
        form = CustomUserCreationForm()
    return render(request, 'App/register.html', {'form': form})

from .forms import EmailOrUsernameAuthenticationForm


def login_view(request):
    # إذا كان المستخدم مسجل دخول بالفعل، إعادة توجيه حسب نوعه
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_panel')
        else:
            return redirect('user_dashboard')
    
    if request.method == 'POST':
        form = EmailOrUsernameAuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user is not None:
                if user.is_active:
                    auth_login(request, user)
                    messages.success(request, 'تم تسجيل الدخول بنجاح')
                   
                    next_url = request.GET.get('next')
                    if next_url:
                        return redirect(next_url)
                    else:
                        # إعادة التوجيه حسب نوع المستخدم
                        if user.is_staff:
                            return redirect(reverse('admin_panel'))
                        else:
                            return redirect(reverse('user_dashboard'))
                else:
                    messages.error(request, 'حسابك غير نشط، يرجى التواصل مع الإدارة')
            else:
                messages.error(request, 'بيانات الدخول غير صحيحة')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    if field == '__all__' or field == 'non_field_errors':
                        messages.error(request, error)
                    else:
                        field_name = form.fields[field].label if field in form.fields else field
                        messages.error(request, f"{field_name}: {error}")
    else:
        form = EmailOrUsernameAuthenticationForm()
    return render(request, 'App/login.html', {'form': form})


def logout_view(request):
    auth_logout(request)
    messages.info(request, 'تم تسجيل الخروج')
    return redirect(reverse('index'))


@login_required(login_url='/login/')
def add_to_cart(request, product_id):
    """إضافة منتج للسلة - يحتاج تسجيل دخول"""
    product = get_object_or_404(Product, pk=product_id)
    cart = request.session.get('cart', {})
    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    request.session['cart'] = cart
    
    # إضافة رسالة نجاح
    messages.success(request, f'تمت إضافة {product.name} إلى السلة بنجاح! ✅')
   
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        from django.http import JsonResponse
        total_count = sum(int(q) for q in cart.values())
        return JsonResponse({'success': True, 'count': total_count})
    return redirect(request.META.get('HTTP_REFERER', reverse('cart')))


@login_required(login_url='/login/')
def remove_from_cart(request, product_id):
    """إزالة منتج من السلة - يحتاج تسجيل دخول"""
    cart = request.session.get('cart', {})
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
    return redirect(reverse('cart'))


@login_required(login_url='/login/')
def cart_view(request):
    """صفحة السلة - تحتاج تسجيل دخول"""
    cart = request.session.get('cart', {})
    items = []
    total = 0
    for pid, qty in cart.items():
        try:
            p = Product.objects.get(pk=int(pid))
        except Product.DoesNotExist:
            continue
        subtotal = p.price * qty
        items.append({'product': p, 'quantity': qty, 'subtotal': subtotal})
        total += subtotal
    return render(request, 'App/cart.html', {'items': items, 'total': total})


from .forms import ProductForm


@staff_member_required(login_url='/login/')
def admin_panel(request):
    """لوحة تحكم الأدمن - تحتاج صلاحية staff"""
    products = Product.objects.all().order_by('-created')
    total_products = products.count()
    
    context = {
        "products": products,
        "total_products": total_products,
    }
    return render(request, "dashboard/index.html", context)


@staff_member_required(login_url='/login/')
def add_product(request):
    """إضافة منتج جديد - تحتاج صلاحية staff"""
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إضافة المنتج بنجاح')
            return redirect("admin_panel")
    else:
        form = ProductForm()

    return render(request, "dashboard/add_product.html", {
        "form": form
    })


def handler403(request, exception):
    """معالج خطأ 403 - Permission Denied"""
    return render(request, '403.html', status=403)

