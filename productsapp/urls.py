from django.urls import path
from . import views
from .forms import ProductsForm
from .models import Products

urlpatterns = [
    path('', views.index, name='index'),
]
