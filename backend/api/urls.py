from django.urls import path
from . import views

urlpatterns = [
   path('login/', views.login),
    path('tfcs/', views.listar_tfcs),
    path('tfcs/meus/', views.meus_tfcs),
    path('tfcs/criar/', views.criar_tfc),
    path('tfcs/<int:pk>/', views.ver_tfc),
    path('tfcs/download/<int:pk>/', views.download_tfc),
    path('tfcs/download/<int:pk>/', views.download_tfc_admin),
    path('tfcs/curso/<str:curso>/', views.tfcs_por_curso),
    path('tfcs/apagar/<int:pk>/',views.apagar_tfc),
    path('tfcs/editar/<int:pk>/',views.editar_tfc),
]