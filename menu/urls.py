# urls.py
from django.urls import path
from . import views



urlpatterns = [
    path('menu/', views.menu_list, name='menu'),
    path('menu/<int:menu_id>/', views.menu_detail, name='menu_detail'),
]
