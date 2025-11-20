from django.shortcuts import render

# Create your views here.
from rest_framework import viewsets
from .models import Crop, Scan
from .serializers import CropSerializer, ScanSerializer

class CropViewSet(viewsets.ModelViewSet):
    queryset = Crop.objects.all()
    serializer_class = CropSerializer

class ScanViewSet(viewsets.ModelViewSet):
    queryset = Scan.objects.all()
    serializer_class = ScanSerializer
