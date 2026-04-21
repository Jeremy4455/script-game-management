from django.db.models import Avg
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Room, SessionRecord, ScriptReview, Booking
from .serializers import (
    RoomSerializer,
    SessionRecordSerializer,
    SessionRecordCreateSerializer,
    ScriptReviewSerializer,
    BookingSerializer,
)


class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all()
    serializer_class = RoomSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticatedOrReadOnly()]
        return [permissions.IsAdminUser()]


class SessionRecordViewSet(viewsets.ModelViewSet):
    queryset = SessionRecord.objects.all()
    serializer_class = SessionRecordSerializer

    def get_serializer_class(self):
        if self.action == 'create':
            return SessionRecordCreateSerializer
        return SessionRecordSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve', 'open_sessions']:
            return [permissions.IsAuthenticatedOrReadOnly()]
        if self.action == 'join':
            return [permissions.IsAuthenticated()]
        return [permissions.IsAdminUser()]

    def get_queryset(self):
        qs = super().get_queryset()
        status_filter = self.request.query_params.get('status')
        date = self.request.query_params.get('date')
        if status_filter:
            qs = qs.filter(status=status_filter)
        if date:
            qs = qs.filter(start_time__date=date)
        return qs.select_related('dm', 'room', 'script').order_by('-start_time')

    @action(detail=False, methods=['get'])
    def open_sessions(self, request):
        """获取未满员的拼本场次"""
        qs = self.get_queryset().filter(status__in=['pending', 'in_progress'])
        tags = request.query_params.get('tags')
        date = request.query_params.get('date')

        if tags:
            for tag in tags.split(','):
                qs = qs.filter(script__tags__icontains=tag.strip())
        if date:
            qs = qs.filter(start_time__date=date)

        open_sessions_list = [s for s in qs if s.current_player_count() < s.max_player_count()]
        serializer = self.get_serializer(open_sessions_list, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def join(self, request, pk=None):
        session = self.get_object()
        if session.current_player_count() >= session.max_player_count():
            return Response({'error': '场次已满'}, status=400)
        player_id = request.data.get('player_id')
        if player_id:
            from users.models import Player
            player = Player.objects.get(id=player_id)
            session.players.add(player)
            return Response({'status': 'joined', 'current_count': session.current_player_count()})
        return Response({'error': '缺少 player_id'}, status=400)


class ScriptReviewViewSet(viewsets.ModelViewSet):
    serializer_class = ScriptReviewSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]

    def get_queryset(self):
        return ScriptReview.objects.filter(script_id=self.kwargs.get('script_pk')).order_by('-created_at')

    def perform_create(self, serializer):
        player = self.request.user.player if hasattr(self.request.user, 'player') else None
        serializer.save(player=player)


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def get_permissions(self):
        if self.action in ['list', 'retrieve']:
            return [permissions.IsAuthenticated()]
        return [permissions.IsAdminUser()]

    def perform_create(self, serializer):
        serializer.save(status='pending')
