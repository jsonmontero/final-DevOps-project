from django.db import models

class User(models.Model):
    code = models.IntegerField(primary_key=True)  # Código como llave primaria
    name = models.CharField(max_length=100)       # Nombre del usuario
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"
