from rest_framework import serializers
from .models import Config, ClassFee

class ConfigSerializer(serializers.ModelSerializer):
    class Meta:
        model = Config
        fields = '__all__'

class ClassFeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClassFee
        fields = '__all__'
