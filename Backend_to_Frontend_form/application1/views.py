from django.shortcuts import render
from application1.forms import ProductsForm
# Create your views here.

def fun(request):
    form1=ProductsForm()
    if request.method=='POST':
        form1=ProductsForm(request.POST)
        if form1.is_valid():
            form1.save()
    context={
        'form1':form1
    }
    return render(request,'frontend/form.html',context)

def index(request):
    context={
        "name":'naresh',
        "age":34
    }
    return render(request,"frontend/index.html",context)
def About(request):
    context={
        "name":'shiva',
        "age":24
    }
    return render(request,"frontend/About.html",context)