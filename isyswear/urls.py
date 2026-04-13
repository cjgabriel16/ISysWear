
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import home  # Import the home view

urlpatterns = [
    path('', include('users.urls')),  # Role select first
    path('home/', home, name='home'),
    path('admin/', admin.site.urls),
    path('panel/', include('adminpanel.urls')),  # Admin panel
    path('products/', include('products.urls')),
    path('cart/', include('cart.urls')),
    path('orders/', include('orders.urls', namespace='orders')),
    path('users/', include('users.urls')),  # Keep for backward compat
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
