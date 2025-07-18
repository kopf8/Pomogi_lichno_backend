"""Для хранения вспомогательных классов и функций проекта."""

from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph, Frame
from reportlab.lib.styles import getSampleStyleSheet

from backend.models import FamilyApplication


class HelpedOnlineHelper:
    """Класс-помощник для модели HelpedOnline и блока "Помогли онлайн"."""

    @staticmethod
    def get_plural_text(number, form1, form2, form3):
        n = abs(number) % 100
        n1 = n % 10
        if 10 < n < 20:
            return form3
        if 1 < n1 < 5:
            return form2
        if n1 == 1:
            return form1
        return form3

    @classmethod
    def get_tons_text(cls, tons_count):
        return (
            cls.get_plural_text(tons_count, 'тонна', 'тонны', 'тонн')
            + ' продуктов передано'
        )

    @classmethod
    def get_applications_received(cls, count):
        return cls.get_plural_text(
            count, 'заявка получена', 'заявки получены', 'заявок получено'
        )

    @classmethod
    def get_applications_processed(cls, count):
        return cls.get_plural_text(
            count, 'заявка обработана', 'заявки обработаны', 'заявок обработано'
        )

    @classmethod
    def get_statistics(cls):
        from backend.models import Status, HelpedOnline

        new_in_count = (
            FamilyApplication.objects.filter(status=Status.NEW_IN).count()
            if FamilyApplication.objects.exists()
            else 0
        )
        completed_count = FamilyApplication.objects.filter(
            status=Status.COMPLETED
        ).count()
        tons_donated = (
            HelpedOnline.objects.first().tons_donated
            if HelpedOnline.objects.exists()
            else 0
        )

        return [
            {
                'count': new_in_count,
                'description': cls.get_applications_received(new_in_count),
            },
            {
                'count': completed_count,
                'description': cls.get_applications_processed(completed_count),
            },
            {'count': tons_donated, 'description': cls.get_tons_text(tons_donated)},
        ]


def generate_pdf(data):
    """Генерирует PDF и возвращает его содержимое."""
    buffer = BytesIO()
    pdfmetrics.registerFont(TTFont('DejaVuSans', 'DejaVuSans.ttf'))
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    style = getSampleStyleSheet()['Normal']
    style.fontName = 'DejavuSans'
    style.fontSize = 12

    y = height - 50
    for key, value in data:
        paragraph = Paragraph(f'{key}: {value}', style=style)
        frame = Frame(20, y - 50, width - 50, 50, showBoundary=0)
        frame.addFromList([paragraph], c)
        y -= 35
        if y < 50:
            c.showPage()
            y = height - 50

    c.save()
    return buffer.getvalue()
