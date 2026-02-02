from rest_framework import serializers
from .models import Invoice, FinancialService

class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = '__all__'
        read_only_fields = ['id', 'criado_em', 'status']

class FinancialServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FinancialService
        fields = '__all__'
