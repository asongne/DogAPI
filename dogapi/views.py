
from rest_framework import viewsets
from .models import Breed, Dog
from .serializers import BreedSerializer, DogSerializer


class DogViewSet(viewsets.ModelViewSet):
    queryset = Dog.objects.select_related("breed").order_by("id")
    serializer_class = DogSerializer


class BreedViewSet(viewsets.ModelViewSet):
    queryset = Breed.objects.order_by("id")
    serializer_class = BreedSerializer