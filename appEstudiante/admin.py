from django.contrib import admin
from appEstudiante.models import Estudiante

# Register your models here.
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'codigo_estudiante', 'carrera', 'anio_ingreso')
    search_fields = ('nombre',)
    list_select_related = ('carrera',) # Optimiza consultas al mostrar la carrera
    autocomplete_fields = ('carrera',) # Permite buscar carreras por nombre en el admin
admin.site.register(Estudiante, EstudianteAdmin)