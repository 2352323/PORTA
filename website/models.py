from django.db import models
from django.utils.text import slugify

class ContactMessage(models.Model):
    # Modelo para mensajes de contacto
    nombre = models.CharField(max_length=120)
    correo = models.EmailField()
    telefono = models.CharField(max_length=30, blank=True)
    asunto = models.CharField(max_length=150)
    mensaje = models.TextField()
    creado_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} - {self.asunto}"

class FAQItem(models.Model):
    # Modelo para elementos de Preguntas Frecuentes (FAQ)
    pregunta = models.CharField(max_length=250)
    respuesta = models.TextField()
    orden = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['orden']

    def __str__(self):
        return self.pregunta

class Recipe(models.Model):
    # Modelo para Recetas (entidad principal)
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    imagen = models.ImageField(upload_to='recipes/')
    resumen = models.CharField(max_length=300)
    descripcion = models.TextField()
    keywords = models.CharField(max_length=250, help_text="Separadas por comas")
    creado_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo