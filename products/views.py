from django.shortcuts import redirect, render, get_object_or_404

from products.forms.product import AccidentForm
from products.models import Accident

def accident_create(request):
    if request.method == 'POST':
        product_form = AccidentForm(request.POST)
        if product_form.is_valid():
            product_form.save()
            return redirect('index')
    product_form = AccidentForm()
    return render(request, 'products/create.html', {'form': product_form})

def index(request):
    products = Accident.objects.all()
    return render(request, 'products/index.html', {'products': products})

def detail(request, id):
    product = get_object_or_404(Accident, id=id)
    return render(request, 'products/detail.html', {'product': product})

def accident_delete(request, id):
    accident = get_object_or_404(Accident, id=id)
    accident.delete()
    return redirect('index')
