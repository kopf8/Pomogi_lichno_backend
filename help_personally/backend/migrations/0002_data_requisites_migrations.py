from django.db import migrations


def create_requisites_data(apps, schema_editor):
    Requisites = apps.get_model('backend', 'Requisites')
    Requisites.objects.get_or_create(
        inn='5017128030',
        defaults={
            'name': 'БФ "ПОМОГИ ЛИЧНО"',
            'kpp': '501701001',
            'ogrn': '1225000027120',
            'current_account': '40701810938000010416',
            'bik': '044525225',
            'executive_director': 'Басакина Наталья Витальевна',
            'email': 'pomogi28@gmail.com',
            'correspondent_account': '301018110400000000225',
            'address': '143591, Московская область, с Рождествено, Сиреневый б-р, д. 4, помещ. 28',
        }
    )


class Migration(migrations.Migration):

    dependencies = [
        ('backend', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_requisites_data),
    ]
