from django.db import models

# Create your models here.

class Watch(models.Model):
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=200)
    price = models.IntegerField()
    description = models.TextField()
    image = models.ImageField(upload_to='watches/')

    def __str__(self):
        return self.name
    

class Cart(models.Model):
    watch=models.ForeignKey(Watch,on_delete=models.CASCADE)
    quantity= models.IntegerField(default=1)

    def __str__(self):
        return self.watch.name