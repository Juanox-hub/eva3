from rest_framework import permissions

class IsAdminOrOwnerReadOnly(permissions.BasePermission):
    """
    - Admin: Acceso total (CRUD).
    - Cliente: Solo lectura (GET) y SOLO a sus propios objetos.
    """
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        # Si es admin, todo permitido
        if request.user.is_superuser:
            return True
        # Si es cliente, solo métodos seguros (GET)
        if request.method in permissions.SAFE_METHODS:
            return True
        return False

    def has_object_permission(self, request, view, obj):
        if request.user.is_superuser:
            return True
        
        # Lógica para verificar propiedad según el modelo
        # Ajusta según el modelo que estés consultando
        if hasattr(obj, 'cliente'): # Para Proyecto
            return obj.cliente.user == request.user
        if hasattr(obj, 'proyecto'): # Para Tarea
            return obj.proyecto.cliente.user == request.user
        if hasattr(obj, 'tarea'): # Para SubTarea
            return obj.tarea.proyecto.cliente.user == request.user
        if hasattr(obj, 'user'): # Para el modelo Cliente mismo
            return obj.user == request.user
            
        return False