from django.shortcuts import render, redirect, get_object_or_404
from .models import FAQItem, Recipe, ContactMessage
from django.contrib import messages

## 🏠 Vista de la página de inicio
def home(request):
    """
    Muestra la página de inicio con una muestra de las últimas 4 recetas.
    """
    # Obtiene las primeras 4 recetas para mostrar en la página principal
    recipes = Recipe.objects.all().order_by('-creado_at')[:4]
    context = {'recipes': recipes}
    return render(request, 'website/home.html', context)



## 📧 Vista del formulario de contacto
def contactame(request):
    """
    Maneja el envío del formulario de contacto y la visualización de la página.
    """
    if request.method == 'POST':
        # Captura y limpia los datos del formulario
        nombre = request.POST.get('nombre','').strip()
        correo = request.POST.get('correo','').strip()
        asunto = request.POST.get('asunto','').strip()
        telefono = request.POST.get('telefono','').strip()
        mensaje = request.POST.get('mensaje','').strip()

        # Validación simple en el servidor para campos obligatorios
        if not nombre or not correo or not asunto or not mensaje:
            messages.error(request, "Por favor complete todos los campos obligatorios.")
            # Redirige a la misma página para mostrar el mensaje de error (patrón PRG)
            return redirect('contactame')

        # Crea y guarda el mensaje en la base de datos
        ContactMessage.objects.create(
            nombre=nombre, correo=correo, telefono=telefono,
            asunto=asunto, mensaje=mensaje
        )
        messages.success(request, "Mensaje enviado. ¡Gracias!")
        return redirect('contactame') # Redirige después de un envío exitoso

    # Muestra la plantilla del formulario si el método es GET
    return render(request, 'website/contactame.html')



## ❓ Vista de Preguntas Frecuentes (FAQ)
def fyq(request):
    """
    Muestra la lista de Preguntas Frecuentes, ordenadas por el campo 'orden'.
    """
    items = FAQItem.objects.all() # El orden está definido en el Meta del modelo
    return render(request, 'website/fyq.html', {'items': items})



## 📚 Vista de Lista de Recetas
def open_list(request):
    """
    Muestra una lista completa de todas las recetas.
    """
    items = Recipe.objects.all()
    return render(request, 'website/open_list.html', {'items': items})


## 🔍 Vista de Detalle de Receta
def open_detail(request, slug):
    """
    Muestra el detalle de una receta específica usando su slug.
    Retorna 404 si la receta no se encuentra.
    """
    # Busca la receta por el campo 'slug' y devuelve 404 si no existe
    item = get_object_or_404(Recipe, slug=slug)
    return render(request, 'website/open_detail.html', {'item': item})