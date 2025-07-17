import os
from django.db import models
from django.conf import settings
from django.core.files.base import ContentFile

from backend.utils import generate_pdf
from backend.constants import RequisitesConst


class Requisites(models.Model):
    """Модель реквизитов."""

    name = models.CharField('Организация', max_length=RequisitesConst.MAX_LENGTH)
    inn = models.CharField(
        'ИНН', max_length=RequisitesConst.INN_MAX_LENGTH, unique=True
    )
    kpp = models.CharField('КПП', max_length=RequisitesConst.KPP_BIK_MAX_LENGTH)
    ogrn = models.CharField('ОГРН/ОГРНИП', max_length=RequisitesConst.OGRN_MAX_LENGTH)
    current_account = models.CharField(
        'Расчётный счёт', max_length=RequisitesConst.ACCOUNT_MAX_LENGTH
    )
    bik = models.CharField('БИК', max_length=RequisitesConst.KPP_BIK_MAX_LENGTH)
    bank = models.CharField('Банк', max_length=RequisitesConst.BANK_MAX_LENGTH)
    executive_director = models.CharField(
        'Директор',
        max_length=RequisitesConst.MAX_LENGTH,
    )
    email = models.EmailField(
        'Почта',
    )
    correspondent_account = models.CharField(
        'Корреспондентский счёт',
        max_length=RequisitesConst.ACCOUNT_MAX_LENGTH,
    )
    address = models.TextField(
        'Юридический адрес',
    )
    pdf_file = models.FileField(
        upload_to=settings.REQUISITES_FOLDER, blank=True, null=True
    )

    class Meta:
        verbose_name = 'Реквизиты'
        verbose_name_plural = 'Реквизиты'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        data = [
            ('Организация', self.name),
            ('ИНН', self.inn),
            ('КПП', self.kpp),
            ('ОГРН/ОГРНИП', self.ogrn),
            ('Расчётный счёт', self.current_account),
            ('БИК', self.bik),
            ('Банк', self.bank),
            ('Директор', self.executive_director),
            ('Почта', self.email),
            ('Корреспондентский счёт', self.correspondent_account),
            ('Юридический адрес', self.address),
        ]
        pdf_bytes = generate_pdf(data)
        if self.pk:
            old_instance = Requisites.objects.get(pk=self.pk)
            if old_instance.pdf_file and os.path.exists(old_instance.pdf_file.path):
                os.remove(old_instance.pdf_file.path)

        self.pdf_file.save(
            f'{self.inn}_requisites.pdf', ContentFile(pdf_bytes), save=False
        )
        super().save(*args, **kwargs)
