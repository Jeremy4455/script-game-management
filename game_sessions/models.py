from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from scripts.models import Script
from users.models import DMEmployee, Player


class Room(models.Model):
    """游戏房间"""
    name = models.CharField(max_length=100, verbose_name='房间名称')
    capacity = models.IntegerField(verbose_name='最大玩家数')
    status = models.CharField(max_length=20, default='空闲', verbose_name='状态')
    facilities = models.TextField(blank=True, verbose_name='设施')

    class Meta:
        verbose_name = '房间'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name


class SessionRecord(models.Model):
    """开本记录 - 游戏场次"""
    STATUS_CHOICES = [
        ('pending', '待开本'),
        ('in_progress', '进行中'),
        ('completed', '已完成'),
        ('cancelled', '已取消'),
    ]

    start_time = models.DateTimeField(verbose_name='开始时间')
    end_time = models.DateTimeField(verbose_name='结束时间')
    dm = models.ForeignKey(DMEmployee, on_delete=models.CASCADE, verbose_name='DM')
    room = models.ForeignKey(Room, on_delete=models.CASCADE, verbose_name='房间')
    script = models.ForeignKey(Script, on_delete=models.CASCADE, verbose_name='剧本')
    players = models.ManyToManyField(Player, related_name='game_history', verbose_name='玩家')
    cost = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='费用')
    feedback = models.TextField(blank=True, verbose_name='反馈')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '开本记录'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.script.name} - {self.dm.nickname} - {self.start_time.strftime("%m-%d %H:%M")}'

    def current_player_count(self):
        return self.players.count()

    def max_player_count(self):
        return self.script.player_count


class ScriptReview(models.Model):
    """剧本评论"""
    script = models.ForeignKey(Script, on_delete=models.CASCADE, related_name='reviews', verbose_name='剧本')
    player = models.ForeignKey(Player, on_delete=models.CASCADE, verbose_name='玩家')
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='评分'
    )
    comment = models.TextField(verbose_name='评论内容')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '剧本评论'
        verbose_name_plural = verbose_name
        unique_together = ['script', 'player']

    def __str__(self):
        return f'{self.player.nickname} - {self.script.name} ({self.rating}星)'


class Booking(models.Model):
    """玩家预约"""
    STATUS_CHOICES = [
        ('pending', '待确认'),
        ('confirmed', '已确认'),
        ('paid', '已支付'),
        ('cancelled', '已取消'),
        ('refunded', '已退款'),
    ]

    player = models.ForeignKey(Player, on_delete=models.CASCADE, verbose_name='玩家')
    script = models.ForeignKey(Script, on_delete=models.CASCADE, verbose_name='剧本')
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, verbose_name='房间')
    dm = models.ForeignKey(DMEmployee, on_delete=models.SET_NULL, null=True, verbose_name='DM')
    booking_time = models.DateTimeField(verbose_name='预约时间')
    deposit = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='定金')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending', verbose_name='状态')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '预约记录'
        verbose_name_plural = verbose_name

    def __str__(self):
        return f'{self.player.nickname} 预约 {self.script.name}'
