from django.shortcuts import render, redirect
from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from .forms import RegistrationForm, UserForm, UserProfileForm
from .models import UserProfile
from cart.models import Cart, CartItem
from cart.views import _cart_id
from orders.models import Order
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
            
            # Generate unique username
            base_username = email.split("@")[0]
            username = base_username
            counter = 1
            while auth.models.User.objects.filter(username=username).exists():
                username = f"{base_username}{counter}"
                counter += 1
            
            user = auth.models.User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()

            # Create Profile (Signal handles this but we update phone)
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
    orders = Order.objects.filter(user=request.user, is_ordered=True).order_by('-created_at')
    orders_count = orders.count()
    recent_orders = orders[:5]
    
    context = {
        'user': request.user,
        'userprofile': userprofile,
        'orders_count': orders_count,
        'recent_orders': recent_orders,
    }
    return render(request, 'accounts/dashboard.html', context)

@login_required(login_url='login')
def my_orders(request):
    userprofile = UserProfile.objects.get(user=request.user)
    orders = Order.objects.filter(user=request.user, is_ordered=True).order_by('-created_at')
    
    context = {
        'userprofile': userprofile,
        'orders': orders,
    }
    return render(request, 'accounts/my_orders.html', context)

@login_required(login_url='login')
def edit_profile(request):
    userprofile = UserProfile.objects.get(user=request.user)
    
    if request.method == 'POST':
        # Update User info
        request.user.first_name = request.POST.get('first_name', '')
        request.user.last_name = request.POST.get('last_name', '')
        request.user.save()
        
        # Update Profile info
        userprofile.phone_number = request.POST.get('phone_number', '')
        userprofile.address_line_1 = request.POST.get('address_line_1', '')
        userprofile.address_line_2 = request.POST.get('address_line_2', '')
        userprofile.city = request.POST.get('city', '')
        userprofile.state = request.POST.get('state', '')
        userprofile.country = request.POST.get('country', '')
        
        # Handle profile picture
        if 'profile_picture' in request.FILES:
            userprofile.profile_picture = request.FILES['profile_picture']
        
        userprofile.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('edit_profile')
    
    context = {
        'userprofile': userprofile,
    }
    return render(request, 'accounts/edit_profile.html', context)

@login_required(login_url='login')
def change_password(request):
    userprofile = UserProfile.objects.get(user=request.user)
    
    if request.method == 'POST':
        current_password = request.POST.get('current_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        user = request.user
        
        if new_password != confirm_password:
            messages.error(request, 'Passwords do not match!')
            return redirect('change_password')
        
        if not user.check_password(current_password):
            messages.error(request, 'Current password is incorrect!')
            return redirect('change_password')
        
        user.set_password(new_password)
        user.save()
        
        # Re-login user after password change
        auth.login(request, user)
        messages.success(request, 'Password changed successfully!')
        return redirect('dashboard')
    
    context = {
        'userprofile': userprofile,
    }
    return render(request, 'accounts/change_password.html', context)

