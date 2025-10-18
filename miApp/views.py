from django.shortcuts import render
from .models import Product
# Create your views here.
def main(request):
    return render(request, 'index.html')

def index(request, category_name=None):
    # mostrar productos
    products = {}
    if category_name:
        filtered_products = Product.objects.filter(category=category_name)
        products['allProduct'] = filtered_products
    else:
        allProduct = Product.objects.all()
        products['allProduct'] = allProduct

    # categorías para la navbar
    category = Product.objects.values_list('category', flat=True).distinct()
    products['category'] = category
    
    return render(request,'index.html', products)

def detail(request, product_id):

    detail_list = {}
    detail = Product.objects.get(id=product_id)
    detail_list['detail'] = detail
    
    return render(request, "detail.html", detail_list)


