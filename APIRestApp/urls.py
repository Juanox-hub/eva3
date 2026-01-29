from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import (
    ClienteViewSet, 
    ProyectoViewSet, 
    TareaViewSet, 
    SubTareaViewSet
)

# Configuración del Router de DRF
# Esto genera automáticamente las URLs para: GET, POST, PUT, PATCH, DELETE
router = DefaultRouter()
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'proyectos', ProyectoViewSet, basename='proyecto')
router.register(r'tareas', TareaViewSet, basename='tarea')
router.register(r'subtareas', SubTareaViewSet, basename='subtarea')

urlpatterns = [
    # Rutas generadas por el Router (CRUD principal)
    path('', include(router.urls)),

    # Endpoints de Autenticación JWT (Requerimiento 3.1.2)
    # POST /api/token/ -> Login (Retorna access y refresh token)
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    
    # POST /api/token/refresh/ -> Refrescar token expirado
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]