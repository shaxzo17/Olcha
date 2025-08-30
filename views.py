from django.shortcuts import render
from rest_framework.generics import ListAPIView, RetrieveAPIView
from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer
from rest_framework import permissions
from .permission import WorkingHoursPermission


class CategoryListAPIView(ListAPIView):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated, WorkingHoursPermission]

    def get_queryset(self):
        return Category.objects.filter(parent__isnull=True)


class SubcategoryListAPIView(ListAPIView):
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated, WorkingHoursPermission]

    def get_queryset(self):
        parent_slug = self.kwargs['parent_slug']
        parent_category = Category.objects.get(slug=parent_slug)
        return parent_category.children.all()


class ProductListAPIView(ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, WorkingHoursPermission]

    def get_queryset(self):
        category_slug = self.kwargs.get('category_slug')
        if category_slug:
            return Product.objects.filter(category__slug=category_slug)
        return Product.objects.all()


class ProductDetailAPIView(RetrieveAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated, WorkingHoursPermission]
    lookup_field = 'slug'
    queryset = Product.objects.all()
