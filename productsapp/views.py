from django.shortcuts import render, redirect
from .models import Products
from .forms import ProductsForm


# Create your views here.
def index(request):
    products = Products.objects.all()
    context = {'products': products}
    return render(request, 'index.html', context)


def add(request):
    if request.method == 'POST':
        form = ProductsForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = ProductsForm
    return render(request, 'add.html', {'form': form})
