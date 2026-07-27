from rest_framework import serializers
from .models import Telefon

class TelefonSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nomi = serializers.CharField(max_length=100)
    brend = serializers.CharField(max_length=100)
    narxi = serializers.DecimalField(max_digits=10, decimal_places=2)
    xotira = serializers.IntegerField()

    