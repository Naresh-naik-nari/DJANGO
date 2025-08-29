from django.shortcuts import render,redirect
from application1.table import studentData
from application1.models import student

def fun1(request):
    form=student.objects.all()
    data=studentData()
    if request.method=="POST":
        data=studentData(request.POST)
        if data.is_valid:
            data.save()
    context={
        "data":data,
        'form':form
    }
    return render(request,"Index/index.html",context)
    
def delete(request,id):
    delete_Data=student.objects.filter(id=id)
    delete_Data.delete()
    return redirect('home')

def edit(request,id):
    data1=student.objects.get(id=id)
    form=studentData()
    if request.method=='POST':
        form=studentData(request.POST,instance=data1)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form=studentData(instance=data1)
    context={
        'form':form
    }
    return render(request,"Index/edit.html",context)
def view(request,id):
    table=student.objects.all()
    context={
        'table':table
    }
    return render(request,"Index/table.html",context)