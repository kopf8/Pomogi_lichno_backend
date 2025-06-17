from django.db import models
from backend.models import FamilyCard, BaseComment


class FamilyCardComments(BaseComment):
    family = models.ForeignKey(
        FamilyCard,
        verbose_name=FamilyCard._meta.verbose_name,
        related_name='comments',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Комментарий к семье'
        verbose_name_plural = 'Комментарии к семье'
