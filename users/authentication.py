import jwt
import datetime
from django.conf import settings
from rest_framework import authentication, exceptions
from rest_framework.authentication import get_authorization_header
from .models import Player, DMEmployee


def create_jwt_token(user_type, user_id, username, nickname):
    """生成 JWT token"""
    payload = {
        'user_type': user_type,
        'user_id': user_id,
        'username': username,
        'nickname': nickname,
        'exp': datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=settings.JWT_EXPIRATION_HOURS),
        'iat': datetime.datetime.now(datetime.timezone.utc),
    }
    return jwt.encode(payload, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)


def decode_jwt_token(token):
    """解码 JWT token"""
    try:
        return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise exceptions.AuthenticationFailed('Token 已过期')
    except jwt.InvalidTokenError:
        raise exceptions.AuthenticationFailed('无效的 Token')


class JWTAuthentication(authentication.BaseAuthentication):
    """JWT 认证后端"""

    def authenticate(self, request):
        auth = get_authorization_header(request).decode('utf-8').split()
        if not auth or auth[0].lower() != 'bearer':
            return None

        if len(auth) == 1:
            raise exceptions.AuthenticationFailed('无效的认证头')
        elif len(auth) > 2:
            raise exceptions.AuthenticationFailed('无效的认证头')

        payload = decode_jwt_token(auth[1])
        user_type = payload.get('user_type')

        if user_type == 'player':
            try:
                user = Player.objects.get(id=payload['user_id'])
            except Player.DoesNotExist:
                raise exceptions.AuthenticationFailed('用户不存在')
        elif user_type == 'dm':
            try:
                user = DMEmployee.objects.get(id=payload['user_id'])
            except DMEmployee.DoesNotExist:
                raise exceptions.AuthenticationFailed('用户不存在')
        else:
            raise exceptions.AuthenticationFailed('未知的用户类型')

        return (user, payload)

    def authenticate_header(self, request):
        return 'Bearer'
