from rest_framework import serializers

from backend.models import Requisites, Contacts


class RequisitesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Requisites
        fields = (
            'id',
            'name',
            'inn',
            'kpp',
            'ogrn',
            'current_account',
            'bik',
            'executive_director',
            'email',
            'correspondent_account',
            'address',
        )


class ContactsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contacts
        fields = '__all__'
