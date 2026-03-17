from rest_framework.generics import GenericAPIView
from rest_framework.mixins import (
    CreateModelMixin, ListModelMixin, RetrieveModelMixin,
    UpdateModelMixin, DestroyModelMixin
)
from rest_framework.response import Response
from .models import Product, Tag, Category, Review
from .serializers import ProductSerializer, TagSerializer, CategorySerializer, ReviewSerializer



class ProductListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Product.objects.select_related('category').prefetch_related('tags')
    serializer_class = ProductSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)
    


class ProductDetailView(GenericAPIView, RetrieveModelMixin, UpdateModelMixin, DestroyModelMixin):
    queryset = Product.objects.select_related('category').prefetch_related('tags')
    serializer_class = ProductSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk=pk)

    def put(self, request, pk):
        return self.update(request, pk=pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk=pk)

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
    


class TagListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)


class TagDeleteView(GenericAPIView, DestroyModelMixin):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
    

class ReviewCreateView(GenericAPIView, CreateModelMixin):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def post(self, request):
        return self.create(request)
    

class ProductReviewListView(GenericAPIView, ListModelMixin):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        product_id = self.kwargs['product_id']
        return Review.objects.filter(product_id=product_id).select_related('user')

    def get(self, request, product_id):
        return self.list(request)
    


class ReviewDeleteView(GenericAPIView, DestroyModelMixin):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def delete(self, request, pk):
        return self.destroy(request, pk=pk)
    


class CategoryListCreateView(GenericAPIView, ListModelMixin, CreateModelMixin):
    queryset = Category.objects.select_related('parent')
    serializer_class = CategorySerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)