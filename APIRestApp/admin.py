from django.contrib import admin
from .models import Cliente, Proyecto, Tarea, SubTarea

# Opción 1: Registro simple (Para que aparezcan rápido)
# admin.site.register(Cliente)
# admin.site.register(Proyecto)
# admin.site.register(Tarea)
# admin.site.register(SubTarea)

# Opción 2: Registro Profesional (Recomendado para tu examen)
# Esto mejora la visualización con columnas y buscadores.

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'empresa', 'email', 'activo')
    search_fields = ('nombre', 'empresa', 'email')
    list_filter = ('activo',)

@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'cliente', 'estado', 'progreso', 'fecha_entrega')
    list_filter = ('estado', 'cliente')
    search_fields = ('nombre',)
    # Hacemos el progreso de solo lectura también aquí para evitar trampas manuales
    readonly_fields = ('progreso',) 

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'proyecto', 'estado', 'progreso')
    list_filter = ('estado', 'proyecto')

@admin.register(SubTarea)
class SubTareaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'tarea', 'completada')
    list_filter = ('completada',)