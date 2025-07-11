from datetime import datetime, timedelta
import uuid
import requests
import webbrowser
from get_chrome_paths import get_chrome_paths

from django.utils import timezone

from requests.auth import HTTPBasicAuth


from django.conf import settings
from api.constants import YOOKASSA_ENDPOINT, PAYMENT_JSON
from backend.models import Donation, FamilyCard


def get_payment_list(
    start: str | None = None,
    end: str | None = None,
    status: str = 'succeeded',
    limit: int | None = None,
    cursor: str | None = None,
):
    """Получает список платежей(по умолчанию успешных) юкассы

    Парамеnры:
    start = created_at.gte,
    end = created_at.lte (captured_at, limit, cursor from next_cursor)"""
    auth = HTTPBasicAuth(settings.YOOKASSA_USER, settings.YOOKASSA_PASSWORD)
    url = f'{YOOKASSA_ENDPOINT}?status={status}'
    if start:
        url = url + f'&created_at.gte={start}'
    if end:
        url = url + f'&created_at.lte={end}'
    if limit:
        url = url + f'&limit={limit}'
    if cursor:
        url = url + f'&limit={cursor}'
    response = requests.get(
        url,
        auth=auth,
    )
    return response.json()


def make_payment():
    """Создает платеж. Используется для настройки отладки вэбхука."""
    auth = HTTPBasicAuth(settings.YOOKASSA_USER, settings.YOOKASSA_PASSWORD)
    url = YOOKASSA_ENDPOINT
    header = {'Idempotence-Key': str(uuid.uuid4()), 'Content-Type': 'application/json'}
    response = requests.post(
        url=url,
        auth=auth,
        json=PAYMENT_JSON,
        headers=header,
    )
    confirmation_url = response.json()['confirmation'].get('confirmation_url')
    if settings.DEBUG:
        chrome_path = get_chrome_paths()[0]
        webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))
        webbrowser.open(confirmation_url)
    return confirmation_url


def match_list_from_api_and_from_db(action='check_only'):
    """Сравнивает список уникальных ID платежей. При отсутствии в БД создает."""
    start_list = datetime.now() - timedelta(days=2) + timedelta(hours=3)
    response = get_payment_list(
        start=start_list.isoformat(), status='succeeded', limit=100
    )

    db_payment_list = Donation.objects.values_list('yookassa_payment_id').filter(
        offline__exact=False,
        yookassa_created_at__gte=timezone.make_aware(start_list),
    )
    api_payment_list = response.get('items')
    created = False
    family = None
    if len(api_payment_list) != len(db_payment_list) and db_payment_list:
        for payment in api_payment_list:
            if payment['id'] not in list(db_payment_list[0]):
                obj, created = Donation.objects.get_or_create(
                    yookassa_payment_id=payment['id'],
                    yookassa_created_at=payment['created_at'],
                    value=payment['amount']['value'],
                    currency=payment['amount']['currency'],
                    status=payment['status'],
                    description=payment['description'],
                )
                if payment['metadata'].get('family_ID'):
                    family = FamilyCard.objects.get(payment['metadata']['family_ID'])
                    family.set(family)

    #  TODO возможно отправка письма, о событии?
    result = f'api_list = {len(api_payment_list)} items and db_list  = {
        len(db_payment_list)
    }'
    if created:
        result + (f'\nВ БД отсутствует и добавлен платеж {obj} id: {payment["id"]}')
    if not len(db_payment_list):
        print('Проверьте настройку вэбхука, проведите тестовый платеж.')
    return len(db_payment_list)
