from django.shortcuts import render
from rest_framework.decorators import APIView
from rest_framework.response import Response
from core.serializers import TelefonSerializer
from core.models import Telefon
from rest_framework.exceptions import NotFound
# Create your views here.

class TelefonCreateAPIView(APIView):
    def get(self, request):
        telefonlar = Telefon.objects.all()
        serializer = TelefonSerializer(telefonlar, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TelefonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        telefon = Telefon.objects.create(**serializer.validated_data)
        s = TelefonSerializer(telefon)
        return Response(s.data)

class TelefonDetailAPIView(APIView):
    def get(self, request, pk):
        try:
            telefon = Telefon.objects.get(pk=pk)
        except Telefon.DoesNotExist:
            return NotFound('Telefon not found')
        
        serializer = TelefonSerializer(telefon)
        return Response(serializer.data)

    def put(self, request, pk):
        try:
            telefon = Telefon.objects.get(pk=pk)
        except Telefon.DoesNotExist:
            return NotFound('Telefon not found')
        
        s = TelefonSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        telefon.nomi = s.validated_data['nomi']
        telefon.brend = s.validated_data['brend']
        telefon.narxi = s.validated_data['narxi']
        telefon.xotira = s.validated_data['xotira']
        telefon.save()

        serializer = TelefonSerializer(telefon)
        return Response(serializer.data)

    def delete(self, request, pk):
        try:
            telefon = Telefon.objects.get(pk=pk)
        except Telefon.DoesNotExist:
            return NotFound('Telefon not found')
        
        telefon.delete()
        return Response(status=204)

    def patch(self, request, pk):
        try:
            telefon = Telefon.objects.get(pk=pk)
        except Telefon.DoesNotExist:
            return NotFound('Telefon not found')

        a = TelefonSerializer(data=request.data, partial=True)
        a.is_valid(raise_exception=True)
        nomi = a.validated_data.get('nomi', telefon.nomi)
        brend = a.validated_data.get('brend', telefon.brend)
        narxi = a.validated_data.get('narxi', telefon.narxi)
        xotira = a.validated_data.get('xotira', telefon.xotira)

        if nomi:
            telefon.nomi = nomi
        if brend:
            telefon.brend = brend
        if narxi:
            telefon.narxi = narxi
        if xotira:
            telefon.xotira = xotira

        telefon.save()
        serializer = TelefonSerializer(telefon)
        return Response(serializer.data)