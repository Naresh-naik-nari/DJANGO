from django.shortcuts import render,redirect
from application1.models import *
from application1.form1 import *
from application1.form2 import *
import os
from django.conf import settings
from django.http import HttpResponse


# Create your views here.
def staffData(request):
    data = staffDetails.objects.all()
    context = {
        "data": data,
    }
    return render(request,'frontend/table.html',context)

def fun1(request):
    form1 = staffForm1()
    if request.method == "POST":
        form1 = staffForm1(request.POST)
        if form1.is_valid():
            form1.save()
            return redirect('form2') 
    context = {
        'form1': form1
    }
    return render(request,"frontend/form1.html",context)

def fun2(request):
    form2 = staffForm2()
    if request.method == "POST":
        form2 = staffForm2(request.POST, request.FILES)
        if form2.is_valid():
            form2.save()
            return redirect('staff') 
    context = {
        'form2': form2
    }
    return render(request,"frontend/form2.html",context)

from django.http import Http404

def images(request,id):
    try:
        data=staffDetails.objects.get(id=id)
    except staffDetails.DoesNotExist:
        raise Http404("StaffDetails not found")
    if data.image:
        image_path=os.path.join(settings.MEDIA_ROOT , str(data.image))
        with open (image_path,'rb') as image_file:
            return HttpResponse(image_file.read(),content_type='image/jpeg')
        
        
from django.http import Http404

def delete(request, id):
    try:
        data = staffDetails.objects.get(id=id)
    except staffDetails.DoesNotExist:
        raise Http404("StaffDetails not found")
    if request.method == "POST":
        data.delete()
        return redirect('staff')
    context = {
        'data': data
    }
    return render(request, 'frontend/delete.html', context)

from django.http import Http404

def update(request, id):
    try:
        data = staffDetails.objects.get(id=id)
    except staffDetails.DoesNotExist:
        raise Http404("StaffDetails not found")
    form = staffForm2(instance=data)
    if request.method == "POST":
        form = staffForm2(request.POST, request.FILES, instance=data)
        if form.is_valid():
            form.save()
            return redirect('staff')
    context = {
        'form': form,
        'data': data
    }
    return render(request, 'frontend/update.html', context)
        
