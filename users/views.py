from django.views.decorators.csrf import csrf_exempt
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from .authentication import create_jwt_token
from .models import DMEmployee, Player
from .serializers import DMEmployeeSerializer, PlayerSerializer


@csrf_exempt
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def player_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response({'error': '用户名和密码必填'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        player = Player.objects.get(username=username)
        if not player.check_password(password):
            raise Player.DoesNotExist
        token = create_jwt_token('player', player.id, player.username, player.nickname)
        return Response({
            'token': token,
            'user': {
                'id': player.id,
                'username': player.username,
                'nickname': player.nickname,
                'role': 'player',
            }
        })
    except Player.DoesNotExist:
        return Response({'error': '用户名或密码错误'}, status=status.HTTP_401_UNAUTHORIZED)


@csrf_exempt
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def dm_login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    if not username or not password:
        return Response({'error': '用户名和密码必填'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        dm = DMEmployee.objects.get(username=username)
        if not dm.check_password(password):
            raise DMEmployee.DoesNotExist
        token = create_jwt_token('dm', dm.id, dm.username, dm.nickname)
        return Response({
            'token': token,
            'user': {
                'id': dm.id,
                'username': dm.username,
                'nickname': dm.nickname,
                'role': 'dm',
            }
        })
    except DMEmployee.DoesNotExist:
        return Response({'error': '用户名或密码错误'}, status=status.HTTP_401_UNAUTHORIZED)


class DMEmployeeViewSet(viewsets.ModelViewSet):
    queryset = DMEmployee.objects.filter(is_active=True)
    serializer_class = DMEmployeeSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticatedOrReadOnly()]
        return [permissions.IsAdminUser()]


class PlayerViewSet(viewsets.ModelViewSet):
    queryset = Player.objects.all()
    serializer_class = PlayerSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]
