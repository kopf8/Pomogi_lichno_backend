from datetime import datetime, timedelta
import uuid
import requests
import webbrowser
from django.utils import timezone
import logging
from rest_framework import status

from requests.auth import HTTPBasicAuth


from django.conf import settings
from api.constants import (
    YOOKASSA_ENDPOINT,
    PAYMENT_JSON,
    PAYMENT_LIST_PERIOD,
    PAYMENT_LIST_LIMIT,
)
from backend.models import Donation, FamilyRequest

logger = logging.getLogger(__name__)


def get_payment_list(
    start: str | None = None,
    end: str | None = None,
    payment_status: str | None = 'succeeded',
    limit: int | None = None,
    cursor: str | None = None,
):
    """Получает список платежей(по умолчанию успешных) юкассы

    Парамеnры:
    start = created_at.gte,
    end = created_at.lte (captured_at, limit, cursor from next_cursor)"""
    auth = HTTPBasicAuth(settings.YOOKASSA_USER, settings.YOOKASSA_PASSWORD)
    url = f'{YOOKASSA_ENDPOINT}?status={payment_status}'
    if start:
        url = url + f'&created_at.gte={start}'
    if end:
        url = url + f'&created_at.lte={end}'
    if limit:
        url = url + f'&limit={limit}'
    if cursor:
        url = url + f'&cursor={cursor}'
    response = requests.get(
        url,
        auth=auth,
    )
    if response.status_code != status.HTTP_200_OK:
        raise Exception(response.json())
    else:
        return response


def get_payment_list_for_period(start, limit=PAYMENT_LIST_LIMIT):
    payment_list = []
    response_page = get_payment_list(
        start=start,
        limit=limit,
    ).json()
    for item in response_page['items']:
        payment_list.append(item)
    cursor = response_page.get('next_cursor')
    while cursor:
        response_page = get_payment_list(
            limit=PAYMENT_LIST_LIMIT,
            cursor=cursor,
        ).json()
        for item in response_page['items']:
            payment_list.append(item)
        cursor = response_page.get('next_cursor')
    return payment_list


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
        from get_chrome_paths import get_chrome_paths

        chrome_path = get_chrome_paths()[0]
        webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))
        webbrowser.open(confirmation_url)
    return confirmation_url


def match_list_from_api_and_from_db(days=PAYMENT_LIST_PERIOD):
    """Сравнивает список уникальных ID платежей. При отсутствии в БД создает."""
    start_list = datetime.now() - timedelta(days=days)
    logger.warning('Начало периода: %s', start_list)
    api_payment_list = get_payment_list_for_period(
        start=start_list.isoformat(),
        limit=PAYMENT_LIST_LIMIT,
    )
    db_payment_list = Donation.objects.values_list('yookassa_payment_id').filter(
        offline__exact=False,
        yookassa_created_at__gte=timezone.make_aware(start_list),
    )
    logger.warning('В БД количество за этот период = %s', len(db_payment_list))
    if api_payment_list:
        logger.warning(
            'В ЮКАССЕ количество за этот период = %s\n', len(api_payment_list)
        )
    else:
        return f'Проверьте настройки юкассы.\n api_payment_list = {api_payment_list}'
    count = 0
    if not len(db_payment_list):
        logger.warning(
            'Возможно нужно проверить настройку вэбхука. В БД за этот время 0 платежей.'
        )
        list_in_db = []
    else:
        list_in_db = list(db_payment_list[0])
    if len(api_payment_list) != len(db_payment_list):
        for payment in api_payment_list:
            if payment['id'] not in list_in_db:
                logger.warning('Платеж id = %s, попытка добавления', payment['id'])
                metadata = payment['metadata']
                if not metadata or 'first_name' not in metadata:
                    first_name = 'Анонимно'
                else:
                    first_name = metadata.get('first_name') if metadata else 'Анонимно'
                obj, created = Donation.objects.get_or_create(
                    yookassa_payment_id=payment['id'],
                    yookassa_created_at=payment['created_at'],
                    value=payment['amount']['value'],
                    currency=payment['amount']['currency'],
                    status=payment['status'],
                    description=payment['description'],
                    first_name=first_name,
                    payment_method=payment['payment_method']['type'],
                )
                if payment['metadata'].get('family_request_id'):
                    family_request = FamilyRequest.objects.filter(
                        id=payment['metadata']['family_request_id']
                    )
                    if len(family_request):
                        obj.family_request.add(family_request[0])
                if created:
                    logger.warning(
                        'В БД отсутствал и добавлен платеж c id: %s\n', payment['id']
                    )
                    count += 1
                else:
                    logger.warning(
                        'В БД уже есть и не будет добавлен платеж c id: %s',
                        payment['id'],
                    )
    #  TODO возможно отправка письма, о событии?
    logger.warning('Добавлен %s платеж(-а, -ей)', count)
    return count
