from django.core.management.base import BaseCommand
from django.core.mail import send_mail


class Command(BaseCommand):
    def add_arguments(self, parser):
        parser.add_argument(
            '--from',
            type=str,
            help='Mail FROM:',
        )

        parser.add_argument(
            '--to',
            type=str,
            help='Mail TO:',
        )

    def handle(self, *args, **kwargs):
        mailfrom = kwargs['from'] if kwargs['from'] else 'no-reply@pomogi-lichno.ru'
        mailto = kwargs['to'] if kwargs['to'] else ''

        if mailto == '':
            print('set --to argument for mailto email@address')
            return

        print(f'Start sending email from {mailfrom} to {mailto}')
        send_mail(
            subject='Test email subject',
            message='Test email text',
            from_email=mailfrom,
            recipient_list=[mailto],
            fail_silently=False,
        )
        print('Finish sending email...')
