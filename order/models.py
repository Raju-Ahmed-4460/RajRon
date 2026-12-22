from django.db import models
from users.models import User
from product.models import Category,Product

# Create your models here.
class Cart(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,related_name="cart")
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cart od {self.user.email}"

class CartItem(models.Model):
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,related_name="cartitem")
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()

    def __str__(self):
        return f"{self.quantity} X {self.product.name}"


class Order(models.Model):
    PENDING ="Pending"
    SHIPPED ="Shipped"
    DELIVERED="Delivered"

    STATUS_CHOICES=[
        (PENDING ,"Pending"),
        (SHIPPED ,"Shipped"),
        (DELIVERED,"Delivered"),
    ]
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="order")
    status=models.CharField(choices=STATUS_CHOICES,default=PENDING)
    total_price=models.DecimalField(max_digits=20,decimal_places=2)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"order {self.id} by {self.user.email}"

class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE,related_name="orderitem")
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField()
    price=models.DecimalField(max_digits=20,decimal_places=2)

    def __str__(self):
        return f"{self.quantity} X {self.product.name}"






