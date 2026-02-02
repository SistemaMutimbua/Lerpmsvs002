from academic.models import Conclusion
from finance.models import Invoice

def gerar_conclusao(aluno, ano_letivo):
    if aluno.classe != 12:
        raise Exception("Conclusão só para 12ª classe")

    existe = Conclusion.objects.filter(aluno=aluno).exists()
    if existe:
        return

    Conclusion.objects.create(
        aluno=aluno,
        ano_letivo=ano_letivo,
        status='CONCLUIDO'
    )

    # Taxa de conclusão (se existir)
    Invoice.objects.create(
        aluno=aluno,
        tipo='CONCLUSAO',
        referencia=ano_letivo,
        valor=0  # ou conforme config
    )
