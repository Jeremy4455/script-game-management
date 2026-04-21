from django.db.models import Avg
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Script
from .serializers import ScriptSerializer, ScriptBriefSerializer


class ScriptViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Script.objects.all()
    serializer_class = ScriptSerializer

    def get_serializer_class(self):
        if self.action == 'list':
            return ScriptBriefSerializer
        return ScriptSerializer

    def get_queryset(self):
        qs = Script.objects.all()
        name = self.request.query_params.get('name')
        tags = self.request.query_params.get('tags')
        difficulty = self.request.query_params.get('difficulty')
        player_count = self.request.query_params.get('player_count')

        if name:
            qs = qs.filter(name__icontains=name)
        if tags:
            for tag in tags.split(','):
                qs = qs.filter(tags__icontains=tag.strip())
        if difficulty:
            qs = qs.filter(difficulty=int(difficulty))
        if player_count:
            qs = qs.filter(player_count=int(player_count))
        return qs.order_by('-created_at')

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def favorite(self, request, pk=None):
        return Response({'status': 'favorited'})
