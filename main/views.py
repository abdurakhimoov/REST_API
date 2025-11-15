from django.shortcuts import render
from .models import Category, Product
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import CategorySerialzer, ProductSerializer
from django.shortcuts import get_object_or_404


@api_view(['GET', 'POST'])
def list_category(request):
    if request.method == 'GET':
        category = Category.objects.all()
        ser = CategorySerialzer(category, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        ser = CategorySerialzer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)    


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detail_category(request, id):
    if request.method == 'GET':
        category = get_object_or_404(Category, id=id)
        ser = CategorySerialzer(category)
        return Response(ser.data, status=status.HTTP_200_OK)


    elif request.method == 'PUT':
        category = get_object_or_404(Category, id=id)
        ser = CategorySerialzer(category, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'PATCH':
        category = get_object_or_404(Category, id=id)
        ser = CategorySerialzer(category, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
        
    
    elif request.method == 'DELETE':
        category = get_object_or_404(Category, id=id)
        category.delete()
        return Response({'seccess': 'category deleted'})




@api_view(['GET', 'POST'])
def list_product(request):
    if request.method == 'GET':
        product = Product.objects.all()
        ser = ProductSerializer(product, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        ser = ProductSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def detail_product(request, id):
    if request.method == 'GET':
        product = get_object_or_404(Product, id=id)
        ser = ProductSerializer(product)
        return Response(ser.data, status=status.HTTP_200_OK)
    
    elif request.method == 'PUT':
        product = get_object_or_404(Product, id=id)
        ser = ProductSerializer(product, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_200_OK)
        else:
            return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'PATCH':
        product = get_object_or_404(Product, id=id)
        ser = ProductSerializer(product, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        product = get_object_or_404(Product, id=id)
        product.delete()
        return Response({'success': f'product {id} deleted!'})