from rest_framework import serializers
from .models import TFC, EstudanteInstitucional

class EstudanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstudanteInstitucional
        fields = '__all__'


class TFCSerializer(serializers.ModelSerializer):
    class Meta:
        model = TFC
        fields = '__all__'