from django.shortcuts import render
from .models import Brand, Product

# Create your views here.
def main_page(request):
    brands = Brand.objects.all()
    products = Product.objects.all()

    context = {'brands' : brands, 'products': products}
    return render(request, 'index.html', context)

