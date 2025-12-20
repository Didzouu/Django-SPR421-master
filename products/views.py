from django.shortcuts import redirect, render, get_object_or_404
from .models import Accident

def accident_create(request):
    if request.method == 'POST':
        Accident.objects.create(
            driver1_name=request.POST['driver1_name'],
            driver2_name=request.POST['driver2_name'],
            location=request.POST['location'],
            status='new'
        )
        return redirect('index')
    return render(request, 'products/create.html')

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
