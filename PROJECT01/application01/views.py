from django.shortcuts import render,redirect
from application01.forms import FormData 
from application01.models import customer

# Create your views here.
def customerForm(request):
    form1=FormData()
    data1=customer.objects.all()
    if request.method=="POST":
        form1=FormData(request.POST)
        if form1.is_valid():
            form1.save()
    context={
        "form1":form1,
        "data1":data1
    }
    return render(request,"Index/index.html",context)
        
        
def delete(request,id):
    data1=customer.objects.get(id=id)
    data1.delete()
    return redirect('home')
    


