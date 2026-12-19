from django.db import models
from django.core.exceptions import ValidationError
import os

def validar_arquivo(value):

    extensoes_permitidas = [
        '.pdf',
        '.doc',
        '.docx'
    ]

    ext = os.path.splitext(value.name)[1]

    if ext.lower() not in extensoes_permitidas:

        raise ValidationError(
            'Apenas PDF, DOC e DOCX são permitidos.'
        )

class EstudanteInstitucional(models.Model):
    numero_estudante = models.CharField(max_length=20, unique=True)
    nome = models.CharField(max_length=100)
    curso = models.CharField(max_length=100)
    bi_hash = models.CharField(max_length=255)


class TFC(models.Model):
    autor_nome = models.CharField(max_length=100)
    numero_estudante = models.CharField(
        max_length=20,
        db_index=True
    )
    titulo = models.CharField(max_length=255)
    resumo = models.TextField()
    curso = models.CharField(max_length=100, db_index=True)
    ano = models.IntegerField()
    palavras_chave = models.CharField(max_length=255)
    arquivo = models.FileField(upload_to='tfc/',validators=[validar_arquivo], null=True, blank=True)
    data_submissao = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_submissao']

        
    def __str__(self):
        return self.titulo


