# central/notifications/api_views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import CentralNotification

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def receber_notificacao(request):
    """
    Recebe notificacao de escolas
    """
    data = request.data
    try:
        notif = CentralNotification.objects.create(
            titulo=data['titulo'],
            mensagem=data['mensagem'],
            escola=data['escola'],
            publico='FUNDADOR',
        )
        return Response({'success': True, 'id': notif.id}, status=status.HTTP_201_CREATED)
    except Exception as e:
        return Response({'success': False, 'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
