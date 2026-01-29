from rest_framework import serializers
from .models import Cliente, Proyecto, Tarea, SubTarea

class SubTareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubTarea
        fields = '__all__'

    def validate(self, data):
        # Regla: Una SubTarea solo puede marcarse como completada si pertenece a una tarea existente.
        # DRF valida la existencia de la FK por defecto, pero aquí aseguramos la lógica.
        if data.get('completada') and not data.get('tarea'):
             raise serializers.ValidationError("No se puede completar una subtarea sin asociarla a una tarea.")
        return data

class TareaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarea
        fields = '__all__'

    # Validación específica de campo
    def validate_progreso(self, value):
        if value < 0 or value > 100:
            raise serializers.ValidationError("El progreso debe estar entre 0 y 100.")
        return value

class ProyectoSerializer(serializers.ModelSerializer):
    # Campo calculado: Solo lectura porque se actualiza vía Signals
    progreso = serializers.IntegerField(read_only=True)

    class Meta:
        model = Proyecto
        fields = '__all__'

    # Validación a nivel de objeto (comparar dos campos)
    def validate(self, data):
        # Nota: En un update parcial (PATCH), 'fecha_inicio' podría no venir en data.
        # Usamos self.instance para obtener el valor actual si no viene en la data.
        fecha_inicio = data.get('fecha_inicio')
        fecha_entrega = data.get('fecha_entrega')

        if self.instance: # Si es una edición
            fecha_inicio = fecha_inicio or self.instance.fecha_inicio
            fecha_entrega = fecha_entrega or self.instance.fecha_entrega

        if fecha_inicio and fecha_entrega and fecha_entrega < fecha_inicio:
            raise serializers.ValidationError({
                "fecha_entrega": "La fecha de entrega no puede ser anterior a la fecha de inicio."
            })
        return data

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'
        
    def validate_email(self, value):
        # Validación extra por si acaso, aunque el modelo tenga unique=True
        # esto permite devolver un mensaje de error más limpio en JSON
        cliente_existente = Cliente.objects.filter(email=value)
        if self.instance:
            cliente_existente = cliente_existente.exclude(pk=self.instance.pk)
        
        if cliente_existente.exists():
            raise serializers.ValidationError("Este correo electrónico ya está registrado.")
        return value