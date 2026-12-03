from django.urls import path
from .views import index

urlpatterns = [
    # Master CIF
    path("", index, name="index"),
]