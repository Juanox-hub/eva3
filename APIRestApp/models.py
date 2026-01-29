from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Cliente(models.Model):
    # Vinculamos al usuario de Django para poder filtrar por "request.user"
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='perfil_cliente')
    nombre = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    empresa = models.CharField(max_length=100)
    activo = models.BooleanField(default=True) # Para borrado lógico
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.empresa

class Proyecto(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En Desarrollo', 'En Desarrollo'),
        ('En Pruebas', 'En Pruebas'),
        ('Finalizado', 'Finalizado'),
    ]
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')
    progreso = models.IntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='proyectos')
    fecha_inicio = models.DateField()
    fecha_entrega = models.DateField()

class Tarea(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En Progreso', 'En Progreso'),
        ('Bloqueada', 'Bloqueada'),
        ('Completada', 'Completada'),
    ]
    titulo = models.CharField(max_length=150)
    descripcion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='Pendiente')
    progreso = models.IntegerField(
        default=0, 
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='tareas')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

class SubTarea(models.Model):
    titulo = models.CharField(max_length=150)
    completada = models.BooleanField(default=False)
    tarea = models.ForeignKey(Tarea, on_delete=models.CASCADE, related_name='subtareas')
    fecha_creacion = models.DateTimeField(auto_now_add=True)