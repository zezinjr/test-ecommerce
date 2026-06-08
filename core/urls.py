from rest_framework.routers import DefaultRouter

from .viewsets import (
    ProductViewSet,
    CategoryViewSet,
    BrandViewSet,
    ProductReviewViewSet,
    CartViewSet,
    AddressViewSet,
    OrderViewSet,
)

router = DefaultRouter()

router.register(
    r"products",
    ProductViewSet
)

router.register(
    r"categories",
    CategoryViewSet
)

router.register(
    r"brands",
    BrandViewSet
)

router.register(
    r"reviews",
    ProductReviewViewSet
)

router.register(
    r"carts",
    CartViewSet
)

router.register(
    r"addresses",
    AddressViewSet
)

router.register(
    r"orders",
    OrderViewSet
)

urlpatterns = router.urls