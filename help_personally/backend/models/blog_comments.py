from django.db import models
from backend.models import BaseComment, Blog


class BlogComment(BaseComment):
    """Модель комментариев для блога."""

    blog = models.ForeignKey(Blog, related_name='comments', on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'Комментарии к блогу'
        verbose_name_plural = 'Комментарии к блогу'
