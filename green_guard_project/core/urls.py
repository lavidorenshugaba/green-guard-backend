from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CropViewSet, ScanViewSet

router = DefaultRouter()
router.register(r'crops', CropViewSet)
router.register(r'scans', ScanViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
