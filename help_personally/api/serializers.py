from rest_framework import serializers

from ..backend.models.requisites import Requisites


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
            'address'
        )

