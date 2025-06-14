from django.db import models
from backend.models import FamilyApplication, BaseComment


class FamilyApplicationComments(BaseComment):
    family = models.ForeignKey(
        FamilyApplication,
        verbose_name=FamilyApplication._meta.verbose_name,
        related_name='comments',
        on_delete=models.CASCADE,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Комментарий к семье'
        verbose_name_plural = 'Комментарии к семье'
