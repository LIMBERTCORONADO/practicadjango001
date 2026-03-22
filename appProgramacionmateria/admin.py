from django.contrib import admin
from appProgramacionmateria.models import Programacionmateria

# Register your models here.
class ProgramacionmateriaAdmin(admin.ModelAdmin):
    list_display = ('estudiante', 'curso', 'fecha_programacion')
    list_select_related = ('estudiante', 'curso') #optimiza consultas al mostrar estudiante y curso
    autocomplete_fields = ('estudiante', 'curso') #permite buscar estudiantes y cursos
admin.site.register(Programacionmateria, ProgramacionmateriaAdmin)
