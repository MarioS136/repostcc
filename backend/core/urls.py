from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from api import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')),
    path('admin/tfc/download/<int:pk>/', views.download_tfc_admin),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
