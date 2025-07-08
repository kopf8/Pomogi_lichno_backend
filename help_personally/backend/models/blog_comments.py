from django.db import models
from backend.models import AbstractComment, Blog


class BlogComment(AbstractComment):
    """Модель комментариев для блога."""

    blog = models.ForeignKey(
        Blog,
        verbose_name=Blog._meta.verbose_name,
        related_name='comments',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Комментарий к блогу'
        verbose_name_plural = 'Комментарии к блогу'

    def __str__(self):
        return self.blog.title
