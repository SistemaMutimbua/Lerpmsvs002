from rest_framework import serializers
from .models import Discipline, Grade, MiniPauta, PautaGeral

class DisciplineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Discipline
        fields = '__all__'

class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = '__all__'
        read_only_fields = ['locked']

class MiniPautaSerializer(serializers.ModelSerializer):
    class Meta:
        model = MiniPauta
        fields = '__all__'

class PautaGeralSerializer(serializers.ModelSerializer):
    class Meta:
        model = PautaGeral
        fields = '__all__'
