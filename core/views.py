from django.shortcuts import render
from products.models import Product
from django.contrib import messages

def home(request):
    products = Product.objects.all().filter(is_available=True)
    context = {
        'products': products,
    }
    return render(request, 'home.html', context)

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        # Here you can send email or save to database
        messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')
