from django_filters.rest_framework import DjangoFilterBackend

from rest_framework import filters
from rest_framework import viewsets

from .models import (
    Category,
    Brand,
    Product,
    ProductReview,
    Cart,
    Address,
    Order,
)

from .serializers import (
    CategorySerializer,
    BrandSerializer,
    ProductSerializer,
    ProductListSerializer,
    ProductDetailSerializer,
    ProductReviewSerializer,
    CartSerializer,
    AddressSerializer,
    OrderSerializer,
)

class CategoryViewSet(viewsets.ModelViewSet):

    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class BrandViewSet(viewsets.ModelViewSet):

    queryset = Brand.objects.all()
    serializer_class = BrandSerializer

class ProductViewSet(viewsets.ModelViewSet):

    queryset = Product.objects.all()

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter,
    ]

    search_fields = [
        "name",
        "description",
        "category__name",
        "brand__name",
    ]

    filterset_fields = [
        "category",
        "brand",
        "status",
    ]

    ordering_fields = [
        "price",
        "average_rating",
        "created_at",
    ]

    def get_serializer_class(self):

        if self.action == "list":
            return ProductListSerializer

        if self.action == "retrieve":
            return ProductDetailSerializer

        return ProductSerializer

class ProductReviewViewSet(viewsets.ModelViewSet):

    queryset = ProductReview.objects.all()
    serializer_class = ProductReviewSerializer

class CartViewSet(viewsets.ModelViewSet):

    queryset = Cart.objects.prefetch_related(
        "items"
    )

    serializer_class = CartSerializer

class AddressViewSet(viewsets.ModelViewSet):

    queryset = Address.objects.all()
    serializer_class = AddressSerializer

class OrderViewSet(viewsets.ModelViewSet):

    queryset = Order.objects.prefetch_related(
        "items"
    )

    serializer_class = OrderSerializer