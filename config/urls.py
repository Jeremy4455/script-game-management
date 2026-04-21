from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from users.views import DMEmployeeViewSet, PlayerViewSet, player_login, dm_login
from scripts.views import ScriptViewSet
from game_sessions.views import RoomViewSet, SessionRecordViewSet, ScriptReviewViewSet, BookingViewSet

router = DefaultRouter()
router.register(r'dm', DMEmployeeViewSet, basename='dm')
router.register(r'players', PlayerViewSet, basename='players')
router.register(r'scripts', ScriptViewSet, basename='scripts')
router.register(r'rooms', RoomViewSet, basename='rooms')
router.register(r'sessions', SessionRecordViewSet, basename='sessions')
router.register(r'bookings', BookingViewSet, basename='bookings')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/player/login/', player_login, name='player_login'),
    path('api/dm/login/', dm_login, name='dm_login'),
    path('api/', include(router.urls)),
]
