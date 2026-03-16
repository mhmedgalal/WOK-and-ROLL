
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('accounts/', include('django.contrib.auth.urls')),
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
    path('menu/',include('menu.urls')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('accounts/', include('allauth.urls')),
   
]

# إضافة إعدادات الملفات الثابتة (CSS, JS, Images)
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

    # Static files are served automatically by django.contrib.staticfiles
    # when DEBUG=True and 'django.contrib.staticfiles' is in INSTALLED_APPS.
    # If you need an explicit static() mapping for STATIC_URL (not required),
    # you can uncomment the next line and ensure STATICFILES_DIRS is a string path.
    # urlpatterns += static(settings.STATIC_URL, document_root=str(settings.STATICFILES_DIRS[0]))
