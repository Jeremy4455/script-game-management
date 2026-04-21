from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import AbstractUser, AbstractBaseUser
from django.db import models


class StoreManager(AbstractUser):
    """店长 - 系统管理员角色"""
    phone = models.CharField(max_length=15, verbose_name='联系方式')
    nickname = models.CharField(max_length=50, blank=True, verbose_name='花名')
    role = models.CharField(max_length=20, default='admin', verbose_name='权限级别')

    class Meta:
        verbose_name = '店长'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.username


class BaseUser(AbstractBaseUser):
    """用户基类 - 提供 Django 认证所需的属性"""
    USERNAME_FIELD = 'username'

    username = models.CharField(max_length=50, unique=True)
    password = models.CharField(max_length=128)
    nickname = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True

    def set_password(self, raw_password):
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)


class DMEmployee(BaseUser):
    """DM员工 - 主持人"""
    specialty = models.CharField(max_length=200, blank=True, verbose_name='擅长剧本类型')
    performance = models.TextField(blank=True, verbose_name='绩效记录')
    is_active = models.BooleanField(default=True, verbose_name='是否在职')

    class Meta:
        verbose_name = 'DM员工'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.nickname}({self.username})'


class Player(BaseUser):
    """玩家 - 普通用户"""
    points = models.IntegerField(default=0, verbose_name='积分')
    preferences = models.JSONField(default=dict, blank=True, verbose_name='偏好')
    is_active = models.BooleanField(default=True, verbose_name='是否激活')

    class Meta:
        verbose_name = '玩家'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.nickname}({self.username})'
