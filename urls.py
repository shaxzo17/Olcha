from django.urls import path
from .views import CategoryListAPIView,SubcategoryListAPIView , ProductListAPIView , ProductDetailAPIView

urlpatterns = [
    path('',CategoryListAPIView.as_view(),),
    path('category/<slug:parent_slug>/',SubcategoryListAPIView.as_view()),
    path('products/', ProductListAPIView.as_view()),
    path('products/category/<str:category_slug>/', ProductListAPIView.as_view()),
    path('products/<str:slug>/', ProductDetailAPIView.as_view()),
]

