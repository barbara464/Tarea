from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Tarea
from .serializers import TareaSerializer

class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all().order_by('-created_at')
    serializer_class = TareaSerializer

    # Aseguramos que PATCH sea parcial e idempotente
    def partial_update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return super().update(request, *args, **kwargs)

    # fuerza que PUT no se use, solo PATCH
    def update(self, request, *args, **kwargs):
        return Response(
            {"detail": "Usa PATCH para actualizaciones parciales."},
            status=status.HTTP_405_METHOD_NOT_ALLOWED
        )
