from django.db import models

# Create your models here.
class Telefon(models.Model):
    nomi = models.CharField(max_length=100)
    brend = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=10, decimal_places=2)
    xotira = models.IntegerField()
    
    
    def __str__(self):
        return self.nomi