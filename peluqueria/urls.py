from django.contrib import admin
from django.urls import path
from django.shortcuts import render

from aplications.empleados.views import lista_empleados
from aplications.clientes.views import lista_clientes
from aplications.servicios.views import lista_servicios
from aplications.turnos.views import lista_turnos

def home(request):
    return render(request, "index.html")

def login_view(request):
    return render(request, "Login.html")

def register_view(request):
    return render(request, "registro.html")

urlpatterns = [
    path('admin/', admin.site.urls),

    # Home
    path('', home, name='home'),

    # Login y Registro
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),

    # Apps
    path('empleados/', lista_empleados, name='lista_empleados'),
    path('clientes/', lista_clientes, name='lista_clientes'),
    path('servicios/', lista_servicios, name='lista_servicios'),
    path('turnos/', lista_turnos, name='lista_turnos'),
]