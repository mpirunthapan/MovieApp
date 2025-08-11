from django.shortcuts import render
from rest_framework import viewsets
from .models import Moviedata
from .serializers import MoviedataSerializer

class MoviedataViewSet(viewsets.ModelViewSet):
    queryset = Moviedata.objects.all()
    serializer_class = MoviedataSerializer

class ActionViewSet(viewsets.ModelViewSet):
    queryset = Moviedata.objects.filter(genre='Action')
    serializer_class = MoviedataSerializer

class ComedyViewSet(viewsets.ModelViewSet):
    queryset = Moviedata.objects.filter(genre='Comedy')
    serializer_class = MoviedataSerializer

class DramaViewSet(viewsets.ModelViewSet):
    queryset = Moviedata.objects.filter(genre='Drama')
    serializer_class = MoviedataSerializer

class HorrorViewSet(viewsets.ModelViewSet):
    queryset = Moviedata.objects.filter(genre='Horror')
    serializer_class = MoviedataSerializer

class RomanceViewSet(viewsets.ModelViewSet):
    queryset = Moviedata.objects.filter(genre='Romance')
    serializer_class = MoviedataSerializer

