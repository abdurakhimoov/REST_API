from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryListView(APIView):
    def get(self, request):
        category = Category.objects.all()
        ser = CategorySerializer(category, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)

    def post(self, request):
        ser = CategorySerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)


class CategoryDetailView(APIView):
    def get_object(self, id):
        try:
            return Category.objects.get(id=id)
        except Category.DoesNotExist:
            return None
        
    def get(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found'}, status=status.HTTP_400_BAD_REQUEST)
        ser = CategorySerializer(category)
        return Response(ser.data, status=status.HTTP_200_OK)
        
    def put(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found'})
        ser = CategorySerializer(category, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found'})
        ser = CategorySerializer(category, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_200_OK)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, id):
        category = self.get_object(id)
        if not category:
            return Response({'error': 'category not found'})
        category.delete()
        return Response({'success': f'category {id} deleted'}, status=status.HTTP_200_OK)
    


class ProductListView(APIView):
    def get(self, request):
        product = Product.objects.all()
        ser =ProductSerializer(product, many=True)
        return Response(ser.data, status=status.HTTP_200_OK)
    
    def post(self, request):
        ser = ProductSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    


class ProductDetailView(APIView):
    def get_object(self, id):
        try:
            return Product.objects.get(id=id)
        except Product.DoesNotExist:
            return None
        
    def get(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'product not found'}, status=status.HTTP_400_BAD_REQUEST)
        ser = ProductSerializer(product)
        return Response(ser.data, status=status.HTTP_200_OK)
    
    def put(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'error': 'product not found'}, status=status.HTTP_400_BAD_REQUEST)
        ser = ProductSerializer(product, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'errors': 'product not found'}, status=status.HTTP_400_BAD_REQUEST)
        ser = ProductSerializer(product, data=request.data, partial=True)
        if ser.is_valid():
            ser.save()
            return Response(ser.data, status=status.HTTP_201_CREATED)
        return Response(ser.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, id):
        product = self.get_object(id)
        if not product:
            return Response({'errors': 'product not found'}, status=status.HTTP_400_BAD_REQUEST)
        product.delete()
        return Response({'success': f'product {id} deleted'}, status=status.HTTP_200_OK)