from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    #this field can be empty because it was added after the first migration.
    category= models.CharField(max_length=200, null=True, blank=True)  
    price = models.PositiveIntegerField()
    stock = models.PositiveIntegerField()
    description = models.CharField()
    image = models.TextField()

    def __str__(self):
        return self.name