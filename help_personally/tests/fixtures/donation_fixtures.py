from django.urls import reverse
import pytest

from backend.models import FamilyRequest, FamilyCard


@pytest.fixture
def donation_endpoint_data():
    """
    Предоставляет словарь с валидными данными приходящей от юкассы на вэбхук
    после успешного платежа.
    Используется в тестах для отправки POST-запросов имитирующих вэбхук.
    """
    return {
        'type': 'notification',
        'event': 'payment.succeeded',
        'object': {
            'id': '22d6d597-000f-5000-9000-145f6df21350',
            'status': 'succeeded',
            'paid': 'true',
            'amount': {'value': '333.00', 'currency': 'RUB'},
            'authorization_details': {
                'rrn': '603668680243',
                'auth_code': '000000',
                'three_d_secure': {'applied': 'true'},
            },
            'created_at': '2018-07-10T14:27:54.691Z',
            'description': 'Заказ №72',
            'expires_at': '2018-07-17T14:28:32.484Z',
            'metadata': {'family_request_id': '1', 'first_name': 'Вася'},
            'payment_method': {
                'type': 'bank_card',
                'id': '22d6d597-000f-5000-9000-145f6df21d6f',
                'saved': 'false',
                'card': {
                    'first6': '555555',
                    'last4': '4444',
                    'expiry_month': '07',
                    'expiry_year': '2021',
                    'card_type': 'MasterCard',
                    'issuer_country': 'RU',
                    'issuer_name': 'Sberbank',
                },
                'title': 'Bank card *4444',
            },
            'refundable': 'false',
            'test': 'false',
        },
    }


@pytest.fixture
def donation_endpoint_data_with_wrong_family_id():
    """
    Предоставляет словарь с невалидными данными family_id приходящей от юкассы на вэбхук
    после успешного платежа.
    Используется в тестах для отправки POST-запросов имитирующих вэбхук.
    """

    return {
        'type': 'notification',
        'event': 'payment.succeeded',
        'object': {
            'id': '22d6d597-000f-5000-9000-145f6df21351',
            'status': 'succeeded',
            'paid': 'true',
            'amount': {'value': '333.00', 'currency': 'RUB'},
            'authorization_details': {
                'rrn': '603668680243',
                'auth_code': '000000',
                'three_d_secure': {'applied': 'true'},
            },
            'created_at': '2018-07-10T14:27:54.691Z',
            'description': 'Заказ №72',
            'expires_at': '2018-07-17T14:28:32.484Z',
            'metadata': {'family_request_id': '1000'},
            'payment_method': {
                'type': 'bank_card',
                'id': '22d6d597-000f-5000-9000-145f6df21d6f',
                'saved': 'false',
                'card': {
                    'first6': '555555',
                    'last4': '4444',
                    'expiry_month': '07',
                    'expiry_year': '2021',
                    'card_type': 'MasterCard',
                    'issuer_country': 'RU',
                    'issuer_name': 'Sberbank',
                },
                'title': 'Bank card *4444',
            },
            'refundable': 'false',
            'test': 'false',
        },
    }


@pytest.fixture
def donation_endpoint_empty_family_id_data():
    """
    Предоставляет словарь с family_id='', приходящей от юкассы на вэбхук
    после успешного платежа.
    Используется в тестах для отправки POST-запросов имитирующих вэбхук.
    """
    return {
        'type': 'notification',
        'event': 'payment.succeeded',
        'object': {
            'id': '22d6d597-000f-5000-9000-145f6df21352',
            'status': 'succeeded',
            'paid': 'true',
            'amount': {'value': '333.00', 'currency': 'RUB'},
            'authorization_details': {
                'rrn': '603668680243',
                'auth_code': '000000',
                'three_d_secure': {'applied': 'true'},
            },
            'created_at': '2018-07-10T14:27:54.691Z',
            'description': 'Заказ №72',
            'expires_at': '2018-07-17T14:28:32.484Z',
            'metadata': {'family_request_id': ''},
            'payment_method': {
                'type': 'bank_card',
                'id': '22d6d597-000f-5000-9000-145f6df21d6f',
                'saved': 'false',
                'card': {
                    'first6': '555555',
                    'last4': '4444',
                    'expiry_month': '07',
                    'expiry_year': '2021',
                    'card_type': 'MasterCard',
                    'issuer_country': 'RU',
                    'issuer_name': 'Sberbank',
                },
                'title': 'Bank card *4444',
            },
            'refundable': 'false',
            'test': 'false',
        },
    }


@pytest.fixture
def donation_endpoint_empty_first_name_data():
    """
    Предоставляет словарь с family_id='', приходящей от юкассы на вэбхук
    после успешного платежа.
    Используется в тестах для отправки POST-запросов имитирующих вэбхук.
    """
    return {
        'type': 'notification',
        'event': 'payment.succeeded',
        'object': {
            'id': '22d6d597-000f-5000-9000-145f6df21352',
            'status': 'succeeded',
            'paid': 'true',
            'amount': {'value': '333.00', 'currency': 'RUB'},
            'authorization_details': {
                'rrn': '603668680243',
                'auth_code': '000000',
                'three_d_secure': {'applied': 'true'},
            },
            'created_at': '2018-07-10T14:27:54.691Z',
            'description': 'Заказ №72',
            'expires_at': '2018-07-17T14:28:32.484Z',
            'metadata': {'first_name': ''},
            'payment_method': {
                'type': 'bank_card',
                'id': '22d6d597-000f-5000-9000-145f6df21d6f',
                'saved': 'false',
                'card': {
                    'first6': '555555',
                    'last4': '4444',
                    'expiry_month': '07',
                    'expiry_year': '2021',
                    'card_type': 'MasterCard',
                    'issuer_country': 'RU',
                    'issuer_name': 'Sberbank',
                },
                'title': 'Bank card *4444',
            },
            'refundable': 'false',
            'test': 'false',
        },
    }


@pytest.fixture
def donation_endpoint_empty_metadata_data():
    """
    Предоставляет словарь с пустым полем metadata, приходящей от юкассы на вэбхук
    после успешного платежа.
    Используется в тестах для отправки POST-запросов имитирующих вэбхук.
    """
    return {
        'type': 'notification',
        'event': 'payment.succeeded',
        'object': {
            'id': '22d6d597-000f-5000-9000-145f6df21352',
            'status': 'succeeded',
            'paid': 'true',
            'amount': {'value': '333.00', 'currency': 'RUB'},
            'authorization_details': {
                'rrn': '603668680243',
                'auth_code': '000000',
                'three_d_secure': {'applied': 'true'},
            },
            'created_at': '2018-07-10T14:27:54.691Z',
            'description': 'Заказ №72',
            'expires_at': '2018-07-17T14:28:32.484Z',
            'metadata': {},
            'payment_method': {
                'type': 'bank_card',
                'id': '22d6d597-000f-5000-9000-145f6df21d6f',
                'saved': 'false',
                'card': {
                    'first6': '555555',
                    'last4': '4444',
                    'expiry_month': '07',
                    'expiry_year': '2021',
                    'card_type': 'MasterCard',
                    'issuer_country': 'RU',
                    'issuer_name': 'Sberbank',
                },
                'title': 'Bank card *4444',
            },
            'refundable': 'false',
            'test': 'false',
        },
    }


@pytest.fixture
def donation_endpoint_fake_metadata_data():
    """
    Предоставляет словарь с metadatа приходящей от юкассы на вэбхук
    после успешного платежа без поля family_id, но с другим каким-то полем.
    Используется в тестах для отправки POST-запросов имитирующих вэбхук.
    """
    return {
        'type': 'notification',
        'event': 'payment.succeeded',
        'object': {
            'id': '22d6d597-000f-5000-9000-145f6df21353',
            'status': 'succeeded',
            'paid': 'true',
            'amount': {'value': '333.00', 'currency': 'RUB'},
            'authorization_details': {
                'rrn': '603668680243',
                'auth_code': '000000',
                'three_d_secure': {'applied': 'true'},
            },
            'created_at': '2018-07-10T14:27:54.691Z',
            'description': 'Заказ №72',
            'expires_at': '2018-07-17T14:28:32.484Z',
            'metadata': {'fake': 'fake'},
            'payment_method': {
                'type': 'bank_card',
                'id': '22d6d597-000f-5000-9000-145f6df21d6f',
                'saved': 'false',
                'card': {
                    'first6': '555555',
                    'last4': '4444',
                    'expiry_month': '07',
                    'expiry_year': '2021',
                    'card_type': 'MasterCard',
                    'issuer_country': 'RU',
                    'issuer_name': 'Sberbank',
                },
                'title': 'Bank card *4444',
            },
            'refundable': 'false',
            'test': 'false',
        },
    }


@pytest.fixture
def create_family_request():
    """Фабрика для создания объектов family_request."""

    def _create_family_request(**kwargs):
        return FamilyRequest.objects.create(**kwargs)

    return _create_family_request


@pytest.fixture
def create_family():
    """Фабрика для создания объектов family."""

    def _create_family(**kwargs):
        return FamilyCard.objects.create(**kwargs)

    return _create_family


@pytest.fixture
def family_url():
    return reverse('api:donation-list')
