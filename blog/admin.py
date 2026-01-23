from django.contrib import admin
from .models import Post, Categoria

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'fecha', 'categoria')
    search_fields = ('titulo', 'cuerpo')
    list_filter = ('fecha', 'autor', 'categoria')

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)