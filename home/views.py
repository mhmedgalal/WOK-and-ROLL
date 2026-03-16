from django.shortcuts import render
from menu.models import Menu, Category
from django.db.models import Q

# Create your views here.
def home(request):
    # جلب جميع الكاتيجوريز
    categories = Category.objects.all()
    
    # جلب المنتجات المميزة (3 برجر و 3 تشيكن)
    burgers = Menu.objects.filter(category__name='Burgers')[:3]
    chicken = Menu.objects.filter(category__name='Chicken')[:3]
    
    # دمج النتائج
    menus = list(burgers) + list(chicken)
    
    context = {
        'categories': categories,
        'menus': menus,
    }
    return render(request, 'home.html', context)