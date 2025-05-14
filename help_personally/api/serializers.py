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
        fields = ('contact_type', 'label', 'details',)

    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.contact_type == 'address':
            data['latitude'] = instance.latitude
            data['longitude'] = instance.longitude

        return data
