from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import ContactInquiry, CompanyInfo, Product, ProductCategory

# MAKE SURE THIS home FUNCTION EXISTS
def home(request):
    company_info = CompanyInfo.objects.first()
    featured_products = Product.objects.filter(is_featured=True, is_active=True)[:6]
    categories = ProductCategory.objects.filter(is_active=True)
    
    return render(request, 'home.html', {
        'company_info': company_info,
        'featured_products': featured_products,
        'categories': categories
    })



def products(request):
    category_id = request.GET.get('category')
    search_query = request.GET.get('search', '')
    
    # Get all active categories
    categories = ProductCategory.objects.filter(is_active=True)
    
    # Get all active products
    products_list = Product.objects.filter(is_active=True)
    
    # Filter by category if selected
    if category_id:
        products_list = products_list.filter(category_id=category_id)
    
    # Filter by search query
    if search_query:
        products_list = products_list.filter(name__icontains=search_query)
    
    context = {
        'products': products_list,
        'categories': categories,
        'selected_category': category_id,
        'search_query': search_query,
    }
    return render(request, 'products.html', context)

def contact(request):
    company_info = CompanyInfo.objects.first()
    
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        product_interest = request.POST.get('product_interest')
        message = request.POST.get('message')
        
        # Save to database
        ContactInquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            product_interest=product_interest,
            message=message
        )
        
        # Try to send email
        try:
            send_mail(
                f'New Inquiry from {name}',
                f'Name: {name}\nEmail: {email}\nPhone: {phone}\nProduct: {product_interest}\nMessage: {message}',
                settings.DEFAULT_FROM_EMAIL,
                [settings.EMAIL_HOST_USER],
                fail_silently=True,
            )
        except:
            pass
        
        messages.success(request, 'Thank you for your inquiry! We will contact you soon.')
        return redirect('contact')
    
    return render(request, 'contact.html', {'company_info': company_info})