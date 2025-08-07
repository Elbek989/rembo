from django.shortcuts import render, redirect, get_object_or_404
from .forms import ClientForm, DriverForm, DealForm
from .models import Deal, Client, Driver
from django.contrib import messages

def home(request):
    return render(request, 'home.html')

def add_client(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('client_list')
    else:
        form = ClientForm()
    return render(request, 'add_client.html', {'form': form})

def add_driver(request):
    if request.method == 'POST':
        form = DriverForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('driver_list')
    else:
        form = DriverForm()
    return render(request, 'add_driver.html', {'form': form})

def client_list(request):
    clients = Client.objects.all()
    return render(request, 'client_list.html', {'clients': clients})

def driver_list(request):
    drivers = Driver.objects.all()
    return render(request, 'driver_list.html', {'drivers': drivers})

def deal_list(request):
    deals = Deal.objects.all()
    return render(request, 'deal_list.html', {'deals': deals})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            user = Client.objects.get(username=username, password=password)
            request.session['user_id'] = user.id
            request.session['is_driver'] = False
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            return redirect('add_deal')
        except Client.DoesNotExist:
            messages.error(request, "Username yoki parol noto‘g‘ri.")
    return render(request, 'login.html')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        phone = request.POST.get('phone')
        if Client.objects.filter(username=username).exists():
            messages.error(request, "Username allaqachon mavjud!")
        else:
            Client.objects.create(username=username, password=password, phone=phone)
            messages.success(request, "Ro‘yxatdan o‘tish muvaffaqiyatli!")
            return redirect('login')
    return render(request, 'register.html')

def logout_view(request):
    request.session.flush()
    messages.success(request, "Tizimdan chiqdingiz.")
    return redirect('home')

def add_deal(request):
    client_id = request.session.get('user_id')
    if not client_id:
        messages.error(request, "Iltimos, tizimga kiring.")
        return redirect('login')
    try:
        client = Client.objects.get(id=client_id)
    except Client.DoesNotExist:
        messages.error(request, "Client topilmadi.")
        return redirect('login')

    if request.method == 'POST':
        form = DealForm(request.POST)
        if form.is_valid():
            deal = form.save(commit=False)
            deal.client = client
            deal.save()
            messages.success(request, "Buyurtma yuborildi.")
            return redirect('deal_list')
    else:
        form = DealForm()
    return render(request, 'add_deals.html', {'form': form})

def driver_login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            driver = Driver.objects.get(username=username, password=password)
            request.session['user_id'] = driver.id
            request.session['is_driver'] = True
            messages.success(request, f"Xush kelibsiz, {driver.username}!")
            return redirect('driver_deal')
        except Driver.DoesNotExist:
            messages.error(request, "Username yoki parol noto‘g‘ri.")
    return render(request, 'driver_login.html')

def driver_deals(request):
    driver_id = request.session.get('user_id')
    if not driver_id:
        messages.error(request, "Tizimga kiring.")
        return redirect('driver_login')
    try:
        driver = Driver.objects.get(id=driver_id)
    except Driver.DoesNotExist:
        messages.error(request, "Haydovchi topilmadi.")
        return redirect('driver_login')

    deals = Deal.objects.filter(driver__isnull=True, category=driver.taxy_cat)
    return render(request, 'driver_deals.html', {'deals': deals, 'driver': driver})

def accept_deal(request, deal_id):
    driver_id = request.session.get('user_id')
    if not driver_id:
        messages.error(request, "Tizimga kiring.")
        return redirect('driver_login')

    driver = get_object_or_404(Driver, id=driver_id)
    deal = get_object_or_404(Deal, id=deal_id)

    if deal.driver is None:
        deal.driver = driver
        deal.is_accepted = True
        deal.save()
        messages.success(request, "Buyurtma qabul qilindi.")
    else:
        messages.info(request, "Bu buyurtma allaqachon qabul qilingan.")
    return redirect('driver_deal')
