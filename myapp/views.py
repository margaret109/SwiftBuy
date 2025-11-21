from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'index.html')


# myapp/views.py
from django.shortcuts import render

def about(request):
    return render(request, 'about.html')  # path relative to templates folder



def products(request):
    return render(request,'products.html')