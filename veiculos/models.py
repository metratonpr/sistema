from django.db import models

# Create your models here.

class Marca(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.nome
    
    class Meta:
        verbose_name = "Marca"
        verbose_name_plural = "Marcas"


class Modelo(models.Model):
    nome = models.CharField(max_length=100)
    marca = models.ForeignKey(Marca, on_delete=models.CASCADE, related_name='modelos')
    
    def __str__(self):
        return f"{self.marca.nome} - {self.nome}"
    
    class Meta:
        verbose_name = "Modelo"
        verbose_name_plural = "Modelos"
        unique_together = ['nome', 'marca']


class Veiculo(models.Model):
    placa = models.CharField(max_length=8, unique=True)
    renvam = models.CharField(max_length=11, unique=True)
    ano = models.IntegerField()
    modelo = models.ForeignKey(Modelo, on_delete=models.CASCADE, related_name='veiculos')
    
    def __str__(self):
        return f"{self.placa} - {self.modelo}"
    
    class Meta:
        verbose_name = "Veículo"
        verbose_name_plural = "Veículos"
