from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Script(models.Model):
    """剧本资源"""
    name = models.CharField(max_length=200, verbose_name='剧本名称')
    author = models.CharField(max_length=200, blank=True, verbose_name='作者')
    publisher = models.CharField(max_length=200, blank=True, verbose_name='发行')
    tags = models.JSONField(default=list, blank=True, verbose_name='标签列表')
    player_count = models.IntegerField(verbose_name='所需玩家人数')
    duration = models.FloatField(verbose_name='时长(小时)')
    description = models.TextField(blank=True, verbose_name='简介')
    average_rating = models.FloatField(default=0, verbose_name='平均评分')
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name='价格')
    difficulty = models.IntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name='难度'
    )
    stock = models.IntegerField(default=0, verbose_name='库存数量')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='创建时间')

    class Meta:
        verbose_name = '剧本'
        verbose_name_plural = verbose_name

    def __str__(self):
        return self.name
