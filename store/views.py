from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.core.paginator import Paginator
from django.conf import settings
from django.db.models import Q
from store.models import Product, Cart, CartItem, UserProfile
from store.forms import SignUpForm
from django.contrib.auth.models import User


def home(request):
    """
    Home page view - displays welcome message based on authentication status.
    Uses if-else logic to differentiate between authenticated and anonymous users.
    """
    context = {
        'page_title': 'Home'
    }
    return render(request, 'home.html', context)


def products(request):
    """
    Products page view - displays all products in a paginated grid layout.
    Includes search functionality to filter products dynamically.
    Uses a for loop to iterate through products with comments explaining the process.
    """
    # Get search query from request parameters
    search_query = request.GET.get('q', '')
    
    # Get all products and filter based on search query
    if search_query:
        # Filter products by name or description using Q objects for OR queries
        products_list = Product.objects.filter(
            Q(name__icontains=search_query) | Q(description__icontains=search_query)
        )
    else:
        products_list = Product.objects.all()
    
    # Set up pagination - display 6 items per page
    paginator = Paginator(products_list, settings.ITEMS_PER_PAGE)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'products': page_obj.object_list,
        'search_query': search_query,
        'page_title': 'Products'
    }
    return render(request, 'products.html', context)


@login_required
def cart(request):
    """
    Cart page view - displays user's shopping cart items.
    Calculates total price dynamically using model properties.
    """
    # Get or create user's cart
    user_cart, created = Cart.objects.get_or_create(user=request.user)
    
    context = {
        'cart': user_cart,
        'cart_items': user_cart.items.all(),
        'total_price': user_cart.total_price,
        'page_title': 'Shopping Cart'
    }
    return render(request, 'cart.html', context)


@login_required
def add_to_cart(request, product_id):
    """Add a product to the user's cart"""
    product = get_object_or_404(Product, id=product_id)
    user_cart, created = Cart.objects.get_or_create(user=request.user)
    
    # Get or create cart item
    cart_item, created = CartItem.objects.get_or_create(
        cart=user_cart,
        product=product,
        defaults={'quantity': 1}
    )
    
    # If item already exists, increment quantity
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    
    return redirect('cart')


@login_required
def remove_from_cart(request, item_id):
    """Remove an item from the user's cart"""
    cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('cart')


@login_required
def update_cart_item(request, item_id):
    """Update the quantity of an item in the cart"""
    if request.method == 'POST':
        cart_item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity > 0:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            cart_item.delete()
    
    return redirect('cart')


@login_required
def profile(request):
    """
    Profile page view - displays user details and profile information.
    Uses template inheritance to extend base.html.
    """
    # Get or create user profile
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    context = {
        'profile': user_profile,
        'page_title': 'Profile'
    }
    return render(request, 'profile.html', context)


@login_required
def edit_profile(request):
    """Edit user profile information including avatar and bio"""
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        # Update text fields
        user_profile.phone = request.POST.get('phone', user_profile.phone)
        user_profile.address = request.POST.get('address', user_profile.address)
        user_profile.city = request.POST.get('city', user_profile.city)
        user_profile.country = request.POST.get('country', user_profile.country)
        user_profile.postal_code = request.POST.get('postal_code', user_profile.postal_code)
        user_profile.bio = request.POST.get('bio', user_profile.bio)
        user_profile.avatar_url = request.POST.get('avatar_url', user_profile.avatar_url)
        
        # Handle avatar file upload
        if 'avatar' in request.FILES:
            user_profile.avatar = request.FILES['avatar']
        
        user_profile.save()
        
        return redirect('profile')
    
    context = {
        'profile': user_profile,
        'page_title': 'Edit Profile'
    }
    return render(request, 'edit_profile.html', context)


def signup(request):
    """
    User signup/registration view.
    Handles both GET (display form) and POST (create user) requests.
    Creates user account, profile, and shopping cart on successful registration.
    """
    # If user is already authenticated, redirect to home
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            # Extract form data
            username = form.cleaned_data['username']
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            first_name = form.cleaned_data.get('first_name', '')
            last_name = form.cleaned_data.get('last_name', '')
            
            # Create new user
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name
            )
            
            # Create shopping cart for the new user
            Cart.objects.get_or_create(user=user)
            
            # Create user profile with optional information
            user_profile = UserProfile.objects.create(
                user=user,
                phone=form.cleaned_data.get('phone', ''),
                address=form.cleaned_data.get('address', ''),
                city=form.cleaned_data.get('city', ''),
                country=form.cleaned_data.get('country', ''),
                postal_code=form.cleaned_data.get('postal_code', '')
            )
            
            # Authenticate and login the user
            authenticated_user = authenticate(username=username, password=password)
            if authenticated_user:
                login(request, authenticated_user)
                return redirect('home')
    else:
        form = SignUpForm()
    
    context = {
        'form': form,
        'page_title': 'Sign Up'
    }
    return render(request, 'signup.html', context)

