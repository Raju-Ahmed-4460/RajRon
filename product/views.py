from django.shortcuts import render
from product.models import Category,Product
from rest_framework.decorators import api_view
from product.serializers import ProductSerializers,CategorySerializer
from django.db.models import Count
from rest_framework import status
from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from rest_framework.response import Response


# Create your views here.
@api_view(['GET','POST'])
def product_view(request):

    if request.method=='GET':
        product=Product.objects.select_related('category').all()
        serializers=ProductSerializers(product,many=True)
        return Response(serializers.data)
    if request.method=='POST':
        serializers=ProductSerializers(data=request.data)
        if serializers.is_valid():
            print(serializers.validated_data)
            serializers.save()
            return Response(serializers.data,status=status.HTTP_200_OK)
        else:
            return Response(serializers.errors,status=status.HTTP_400_BAD_REQUEST)

            
@api_view(['GET','PUT','DELETE'])
def single_product_view(request,pk):

    if request.method=='GET':

        product=get_object_or_404(Product,pk=pk)
        serializer=ProductSerializers(product)
        return Response(serializer.data)
    if request.method=='PUT':
        product=get_object_or_404(Product,pk=pk)
        serializer=ProductSerializers(product,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.svae()
        return Response(serializer.data)

    if request.method=='DELETE':
        product=get_object_or_404(Product,pk=pk)
        p_c=product
        product.delete()
        serializer=ProductSerializers(p_c)
        return Response(serializer.data,status=status.HTTP_204_NO_CONTENT)


@api_view(['GET','POST'])
def category_view(request):
    if request.method=='GET':
        category=Category.objects.annotate(product_cnt=Count('product')).all()
        serializers=CategorySerializer(category,many=True)
        return Response(serializers.data,status=status.HTTP_200_OK)

    if request.method=='POST':
        serializers=CategorySerializer(data=request.data)
        if serializers.is_valid():
            print(serializers.validated_data)
            serializers.save()
            return Response(serializers.data,status=status.HTTP_201_CREATED)
        else:
            return Response(serializers.errors,status=status.HTTP_406_NOT_ACCEPTABLE)


@api_view(['GET','PUT','DELETE'])
def single_category_view(request,pk):
    if request.method=="GET":
        category=get_object_or_404(Category.objects.annotate(product_cnt=Count('product')), pk=pk)
        serializer=CategorySerializer(category)
        return Response(serializer.data,status=status.HTTP_200_OK)


    if request.method=="PUT":
        category=get_object_or_404(Category.objects.annotate(product_cnt=Count('product')), pk=pk)
        serializer=CategorySerializer(category,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_205_RESET_CONTENT)

    if request.method=="DELETE":
        category=get_object_or_404(Category,pk=pk)
        pc=category
        category.delete()
        serializer=CategorySerializer(pc)
        return Response(pc.data,status=status.HTTP_204_NO_CONTENT)
       




    
  




