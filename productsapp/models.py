from django.db import models


# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=20)
    type = models.CharField(max_length=20)
    cost = models.DecimalField(decimal_places=2, max_digits=6)
    quantity = models.IntegerField()
    image = models.ImageField(upload_to='media/')

    def __str__(self):
        return f'{self.name}, {self.type}, {self.cost}, {self.quantity},{self.image}'

    def get_total(self):
        return self.cost * self.quantity
