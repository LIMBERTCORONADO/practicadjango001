from django.contrib import admin
from appCarrera.models import Carrera


@admin.register(Carrera)
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('nombre_carrera', 'code', 'facultad')
    search_fields = ('nombre_carrera', 'code')
    autocomplete_fields = ('facultad',)