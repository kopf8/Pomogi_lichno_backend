from rest_framework import serializers

from information.models import Requisites


class RequisitesSerializer(serializers.ModelSerializer):

    class Meta:
        model = Requisites
        fields = '__all__'

