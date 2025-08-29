from django.shortcuts import render,redirect
from application99.models import staff
from application99.forms import staffForm

# Create your views here.
def staffData(request):
    data1=staff.objects.all()
    form1=staffForm()
    if request.method=="POST":
        form1=staffForm(request.POST)
        if form1.is_valid():
            form1.save()
    context={
        "data1":data1,
        "form1":form1
    }
    return render(request,"Index/index.html",context)

def Delete(request,id):
    staff_obj = staff.objects.filter(id=id)
    staff_obj.delete()
    return redirect('home')


def edit(request,id):
    data=staff.objects.get(id=id)
    form=staffForm()
    if request.method =='POST':
        form=staffForm(request.POST,instance=data)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=staffForm(instance=data)
    context={
        'form':form
    }
    return render(request,'Index/edit.html',context)
    