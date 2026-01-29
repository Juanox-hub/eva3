from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend

# Importaciones locales
from .models import Cliente, Proyecto, Tarea, SubTarea
from .serializers import (
    ClienteSerializer, 
    ProyectoSerializer, 
    TareaSerializer, 
    SubTareaSerializer
)
from .permissions import IsAdminOrOwnerReadOnly

# 1. Configuración de Paginación Estándar
# (Cumple con "Implementar paginación en los listados")
class StandardResultsSetPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100

# 2. ViewSet de Clientes
class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all() # Se refina abajo
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwnerReadOnly]
    pagination_class = StandardResultsSetPagination
    
    # Filtros opcionales si el admin quiere buscar
    filter_backends = [filters.SearchFilter]
    search_fields = ['empresa', 'email']

    def get_queryset(self):
        """
        Regla de Seguridad:
        - Admin: Ve todos los clientes.
        - Cliente: No debería ver la lista de otros clientes.
          (Aquí asumimos que el cliente solo puede ver su propio perfil si consulta la lista)
        """
        user = self.request.user
        if user.is_superuser:
            return Cliente.objects.all()
        # Si es un usuario normal, solo retornamos su propio registro de cliente
        # Esto previene que liste a la competencia.
        return Cliente.objects.filter(user=user, active=True)

    def perform_destroy(self, instance):
        """
        Requerimiento: Eliminación lógica (activo = false)
        En lugar de borrar el registro de la BD, actualizamos el campo.
        """
        instance.activo = False
        instance.save()

# 3. ViewSet de Proyectos
class ProyectoViewSet(viewsets.ModelViewSet):
    serializer_class = ProyectoSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwnerReadOnly]
    pagination_class = StandardResultsSetPagination
    
    # Requerimiento: Filtros por estado y por cliente (automático vía URL)
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['estado', 'cliente'] # Permite: /api/proyectos/?estado=Pendiente
    search_fields = ['nombre', 'descripcion']

    def get_queryset(self):
        """
        Requerimiento: Aislamiento de datos por cliente
        """
        user = self.request.user
        # Si es admin, ve todo
        if user.is_superuser:
            return Proyecto.objects.all()
        
        # Si es cliente, solo ve proyectos asociados a su usuario
        # Se navega: Proyecto -> Cliente -> User
        return Proyecto.objects.filter(cliente__user=user)

# 4. ViewSet de Tareas
class TareaViewSet(viewsets.ModelViewSet):
    serializer_class = TareaSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwnerReadOnly]
    pagination_class = StandardResultsSetPagination
    
    # Requerimiento: Filtros por proyecto
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['proyecto', 'estado'] # Permite: /api/tareas/?proyecto=1

    def get_queryset(self):
        """
        Requerimiento: Aislamiento de datos
        El cliente solo ve tareas de SUS proyectos.
        """
        user = self.request.user
        if user.is_superuser:
            return Tarea.objects.all()
        
        # Se navega: Tarea -> Proyecto -> Cliente -> User
        return Tarea.objects.filter(proyecto__cliente__user=user)

# 5. ViewSet de SubTareas
class SubTareaViewSet(viewsets.ModelViewSet):
    serializer_class = SubTareaSerializer
    permission_classes = [IsAuthenticated, IsAdminOrOwnerReadOnly]
    pagination_class = StandardResultsSetPagination
    
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['tarea']

    def get_queryset(self):
        """
        Requerimiento: Aislamiento de datos
        El cliente solo ve subtareas de SUS tareas.
        """
        user = self.request.user
        if user.is_superuser:
            return SubTarea.objects.all()
        
        # Se navega: SubTarea -> Tarea -> Proyecto -> Cliente -> User
        return SubTarea.objects.filter(tarea__proyecto__cliente__user=user)