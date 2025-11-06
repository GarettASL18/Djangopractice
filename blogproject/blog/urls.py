from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('sobre-mi/', views.sobre_mi, name='sobre_mi'),
    path('contacto/', views.contacto, name='contacto'),
    path('publicacion/editar/<int:pk>/', views.editar_publicacion, name='editar_publicacion'),
    path('publicacion/eliminar/<int:pk>/', views.eliminar_publicacion, name='eliminar_publicacion'),


 # Autenticación
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='inicio'), name='logout'),
    path('registro/', views.registro, name='registro'),

   
]