from rest_framework import serializers
from decimal import Decimal
from product.models import Category,Product


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields=['id','name','description','product_cnt']

    product_cnt=serializers.IntegerField(read_only=True)


class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=['id','name','price','stock','description','price_with_tax','category']



    price_with_tax=serializers.SerializerMethodField(method_name="calculate_tax")

    def calculate_tax(self,product):
        return round(product.price * Decimal(1.1),2)

    def validate_price(self,price):
        if price<0:
            raise serializers.ValidationError("price could not be Negative")
        return price