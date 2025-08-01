from django.core.management.base import BaseCommand
from api.utils import match_list_from_api_and_from_db
from api.constants import PAYMENT_LIST_PERIOD


class Command(BaseCommand):
    help = 'wrap match_list_from_api_and_from_db function.'

    def add_arguments(self, parser):
        parser.add_argument(
            '--days',
            type=int,
            help='The number of days from start date of period to now.',
        )

    def handle(self, *args, **kwargs):
        days = kwargs['days'] if kwargs['days'] else PAYMENT_LIST_PERIOD
        match_list_from_api_and_from_db(days=days)
