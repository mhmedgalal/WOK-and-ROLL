from django.shortcuts import render, get_object_or_404
from .models import Menu, Category

# عرض المنيو بالكامل + فلترة حسب الكاتيجوري
def menu_list(request):
    menus = Menu.objects.all().order_by('category', 'name')
    categories = Category.objects.all()
    
    # Filter by category
    category_ids = request.GET.getlist('category')
    if category_ids:
        menus = menus.filter(category_id__in=category_ids)
    
    # Filter by price range
    try:
        min_price = float(request.GET.get('min_price', 0))
        max_price = float(request.GET.get('max_price', 999999))
        menus = menus.filter(price__gte=min_price, price__lte=max_price)
    except (ValueError, TypeError):
        pass
    
    # Filter best sellers
    if request.GET.get('best_sellers') == 'true':
        menus = menus.filter(is_best_seller=True)
    
    # Count items in each category for the filter display
    categories_with_count = []
    for category in categories:
        count = menus.filter(category=category).count()
        categories_with_count.append({
            'category': category,
            'count': count
        })
    
    context = {
        'menus': menus,
        'categories': categories,
        'categories_with_count': categories_with_count,
        'applied_filters': {
            'categories': category_ids,
            'min_price': request.GET.get('min_price'),
            'max_price': request.GET.get('max_price'),
            'best_sellers': request.GET.get('best_sellers') == 'true'
        }
    }
    return render(request, 'menu.html', context)


# عرض صفحة كاتيجوري منفصلة 
def category_detail(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    menu_items = Menu.objects.filter(category=category)

    context = {
        'category': category,
        'menu_items': menu_items,
    }
    return render(request, 'category_detail.html', context)

def menu_detail(request, menu_id):
    menu_item = get_object_or_404(Menu, id=menu_id)

    # Related items: other menu items in the same category (limit 6)
    related_items = menu_item.category.menu_set.exclude(id=menu_item.id)[:6]

    context = {
        'menu_item': menu_item,
        'related_items': related_items,
    }
    return render(request, 'menu_detail.html', context)