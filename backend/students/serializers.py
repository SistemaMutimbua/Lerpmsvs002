from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = '__all__'
        read_only_fields = ['codigo', 'idade', 'matriculas', 'created_at']

class StudentDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = [
            'id', 'codigo', 'nome', 'sobrenome', 'sexo', 'data_nascimento', 'idade',
            'endereco', 'residencia', 'nacionalidade', 'contacto', 'email', 'telefone',
            'foto', 'doenca', 'cardio', 'alergias', 'ultima_classe', 'escola_anterior',
            'nota_media', 'ano_lectivo', 'classe_pretendida', 'turno',
            'nome_do_encarregado', 'parentesco', 'encarregado_contacto', 'encarregado_profissao',
            'ativo'
        ]
