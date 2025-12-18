from django.shortcuts import render, redirect
from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, UserForm, UserProfileForm
from .models import UserProfile
from cart.models import Cart, CartItem
from cart.views import _cart_id
from urllib.parse import urlparse

def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            first_name = form.cleaned_data['first_name']
            last_name = form.cleaned_data['last_name']
            phone_number = form.cleaned_data['phone_number']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            username = email.split("@")[0]
            user = auth.models.User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()

            # Create Profile (Signal handles this but we update phone)
            # Signal creates empty profile.
            profile = UserProfile.objects.get(user=user)
            profile.phone_number = phone_number
            profile.save()

            messages.success(request, 'Registration successful. Please login.')
            return redirect('login')
    else:
        form = RegistrationForm()
    context = {
        'form': form,
    }
    return render(request, 'accounts/register.html', context)

def login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        
        # We need to authenticate with username because default auth uses username.
        # But we registered with email as username mostly or auto-generated.
        # Let's find user by email.
        try:
            user = auth.models.User.objects.get(email=email)
            user = auth.authenticate(username=user.username, password=password)
            if user is not None:
                auth.login(request, user)
                
                # Merge cart logic here (optional but good practice)
                # If guest user had items in cart, assign them to user.
                try:
                    cart = Cart.objects.get(cart_id=_cart_id(request))
                    is_cart_item_exists = CartItem.objects.filter(cart=cart).exists()
                    if is_cart_item_exists:
                        cart_items = CartItem.objects.filter(cart=cart)
                        # get user cart items
                        # This logic is complex (merging variances). 
                        # For now, simplistic approach: assign cart items to user
                        for item in cart_items:
                            item.user = user
                            item.cart = None 
                            item.save()
                except:
                    pass
                
                url = request.META.get('HTTP_REFERER')
                try:
                    query = urlparse(url).query
                    # simple redirect to store or dashboard
                    return redirect('dashboard')
                except:
                    return redirect('dashboard')
            else:
                messages.error(request, 'Invalid login credentials.')
        except auth.models.User.DoesNotExist:
            messages.error(request, 'User does not exist.')

    return render(request, 'accounts/login.html')

@login_required(login_url='login')
def logout(request):
    auth.logout(request)
    messages.success(request, 'You are logged out.')
    return redirect('login')

@login_required(login_url='login')
def dashboard(request):
    userprofile = UserProfile.objects.get(user=request.user)
    context = {
        'userprofile': userprofile,
    }
    return render(request, 'accounts/dashboard.html', context)
