from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import user_passes_test, login_required
from django.contrib.auth import login
from .models import Publicacion
from .forms import PublicacionForm

# Decorador para permitir solo superusuario
def superuser_required(view_func):
    return user_passes_test(lambda u: u.is_superuser)(view_func)


# Vista principal: mostrar publicaciones y crear nuevas (solo usuarios logueados)
@login_required(login_url='login')
def inicio(request):
    publicaciones = Publicacion.objects.all().order_by('-fecha_creacion')

    if request.method == 'POST':
        form = PublicacionForm(request.POST)
        if form.is_valid():
            nueva_pub = form.save(commit=False)  # No guardamos aún
            nueva_pub.autor = request.user      # Asignamos el usuario logueado
            nueva_pub.save()                     # Guardamos la publicación
            return redirect('inicio')
    else:
        form = PublicacionForm()

    return render(request, 'blog/inicio.html', {'publicaciones': publicaciones, 'form': form})


# Registro de nuevos usuarios
def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)  # Loguear automáticamente
            return redirect('inicio')
    else:
        form = UserCreationForm()
    return render(request, 'blog/registro.html', {'form': form})


# Página "Sobre mí"
def sobre_mi(request):
    return render(request, 'blog/sobre_mi.html')


# Página "Contacto"
def contacto(request):
    return render(request, 'blog/contacto.html')


# Editar publicación (solo superusuario)
@login_required(login_url='login')
@superuser_required
def editar_publicacion(request, pk):
    publicacion = get_object_or_404(Publicacion, pk=pk)
    if request.method == 'POST':
        form = PublicacionForm(request.POST, instance=publicacion)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = PublicacionForm(instance=publicacion)
    return render(request, 'blog/editar_publicacion.html', {'form': form, 'publicacion': publicacion})


# Eliminar publicación (solo superusuario)
@login_required(login_url='login')
@superuser_required
def eliminar_publicacion(request, pk):
    publicacion = get_object_or_404(Publicacion, pk=pk)
    if request.method == 'POST':
        publicacion.delete()
        return redirect('inicio')
    return render(request, 'blog/eliminar_publicacion.html', {'publicacion': publicacion})
