from django.contrib import admin
from django.urls import path
from web import views
from django.conf import settings # Penting untuk konfigurasi media
from django.conf.urls.static import static # Penting untuk melayani file static/media

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='beranda'),
]

# Gabungkan dengan kode yang tadi
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)