from django.contrib import admin
from .models import ContactMessage, FAQItem, Recipe

@admin.register(ContactMessage)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('nombre','correo','asunto','creado_at')

@admin.register(FAQItem)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('pregunta','orden')
    ordering = ('orden',)

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('titulo','creado_at')
    prepopulated_fields = {'slug': ('titulo',)}
