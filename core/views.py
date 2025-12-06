from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistroForm

# Vista 1: Página de Bienvenida
def home(request):
    return render(request, 'core/home.html')

# Vista 2: Formulario de Registro
def registrar(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Datos guardados correctamente!')
            return redirect('home') # Al terminar, vuelve al inicio o donde prefieras
    else:
        form = RegistroForm()

    return render(request, 'core/registro.html', {'form': form})