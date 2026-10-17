from django.contrib import admin
from django.urls import path
from dogapi.controllers import (
    DogList, DogDetail, BreedList, BreedDetail
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/dogs/', DogList.as_view()),
    path('api/dogs/<int:pk>/', DogDetail.as_view()),

    path('api/breeds/', BreedList.as_view()),
    path('api/breeds/<int:pk>/', BreedDetail.as_view()),
]
