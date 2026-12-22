from django.db import models

# Create your models here.
class Category(models.Model):
    name=models.CharField(max_length=250)
    description=models.TextField(blank=True,null=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name=models.CharField(max_length=200)
    price=models.DecimalField(max_digits=20,decimal_places=2)
    stock=models.PositiveIntegerField()
    description=models.TextField()
    image=models.ImageField(upload_to="product/image",null=True,blank=True)
    category=models.ForeignKey(Category,on_delete=models.CASCADE,related_name="product")
    creatd_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name