from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db.models import Avg
from .models import Tarea, Proyecto

@receiver([post_save, post_delete], sender=Tarea)
def actualizar_progreso_proyecto(sender, instance, **kwargs):
    proyecto = instance.proyecto
    # Calculamos el promedio de todas las tareas asociadas
    promedio = proyecto.tareas.aggregate(Avg('progreso'))['progreso__avg'] or 0
    proyecto.progreso = int(promedio)
    proyecto.save()