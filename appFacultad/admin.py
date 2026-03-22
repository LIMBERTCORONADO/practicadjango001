from django.contrib import admin
from appFacultad.models import Facultad


@admin.register(Facultad)
class FacultadAdmin(admin.ModelAdmin):
    list_display = ('nombre_facultad', 'code_facultad')
    search_fields = ('nombre_facultad', 'code_facultad')