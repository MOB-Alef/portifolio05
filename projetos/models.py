from django.db import models
from django.contrib.auth.models import User

class Projeto(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField()
    link = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.titulo

class Comentario(models.Model):
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name="comentarios")
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    texto = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentário de {self.autor.username} em {self.projeto.titulo}"
