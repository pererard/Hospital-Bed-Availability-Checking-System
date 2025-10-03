from django.shortcuts import render

# Create your views here.
# hospital/views.py
from rest_framework import viewsets
from .models import Hospital, Bed
from .serializers import HospitalSerializer, BedSerializer

class HospitalViewSet(viewsets.ModelViewSet):
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer

class BedViewSet(viewsets.ModelViewSet):
    queryset = Bed.objects.all()
    serializer_class = BedSerializer
