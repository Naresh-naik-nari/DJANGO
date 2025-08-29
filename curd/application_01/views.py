from django.shortcuts import render,redirect
from application_01.form import userFrom
from application_01.models import user
from rest_framework.views import APIView
from .form import serializerFrom
from rest_framework import mixins
from rest_framework import generics


# Create your views here.

def student(request):
    form=userFrom()
    if request.method=="POST":
        form=userFrom(request.POST)
        if form.is_valid():
            form.save()
        return redirect("/")
    return render(request,"form.html",{"form":form})

def home(request):
    user_data=user.objects.all()
    return render(request,"home.html",{"user_data":user_data})
    
def userDelete(request,id):
    if request.method=="DELETE":
        user_data=user.objects.get(id=id)
        user_data.delete()
    return redirect("/")

  

        
        


