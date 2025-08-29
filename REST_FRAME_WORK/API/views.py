from django.shortcuts import render
from rest_framework.decorators import api_view 
from .serializer import UserSerializer
from rest_framework.response import Response
from rest_framework import status,mixins,generics
from django.views.decorators.http import require_http_methods
from .models import User
from rest_framework import viewsets


# Create your views here.
@api_view(['GET'])
def get_user(request):
    user=User.objects.all()
    serializer=UserSerializer(user,many=True)
    return render(request,'table.html',{'data':serializer.data})


def get_data(request):
    return render(request,"post.html")


@api_view(['POST'])
def post(request):
    if request.method == 'POST':
        serializer = UserSerializer(data=request.data)  
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@require_http_methods (['POST'])
def post_user(request):
    serializer=UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET','PUT','DELETE'])
def user_detailes(request,id):
    try:
        user=User.objects.get(id=id)  
    except User.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    if request.method=='GET':
        serializer=UserSerializer(user)
        return Response(serializer.data)
    elif request.method=='PUT':
        serializer=UserSerializer(user,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)   
    elif request.method=='DELETE':
        user.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
    
class studentclass(mixins.ListModelMixin,
                   mixins.CreateModelMixin,
                   mixins.RetrieveModelMixin,
                   mixins.UpdateModelMixin,
                   mixins.DestroyModelMixin,
                   generics.GenericAPIView):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    
    def get(self,request):
        return self.list(request)
    
    def post(self,request):
        return self.create(request)
    
    def get(self,request,pk):
        return self.retrieve(request,pk)
    
    def put(self,request,pk):
        return self.update(request,pk)
    
    def delete(self,request,pk):
        return self.destroy(request,pk)
    
    
class studentclass1(generics.ListCreateAPIView):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    
class studentclass2(generics.RetrieveUpdateDestroyAPIView):
    queryset=User.objects.all()
    serializer_class=UserSerializer
    
class UserViewSet(viewsets.ModelViewSet):
   def list(self,request):
       queryset=User.objects.all()
       serializer=UserSerializer(queryset,many=True)
       return Response(serializer.data)
   
   def create(self,request):
       serializer=UserSerializer(data=request.data)
       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data,status=status.HTTP_201_CREATED)
       return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
   
   def retrieve(self,request,pk=None):
       queryset=User.objects.all()
       user=User.objects.get(id=pk)
       serializer=UserSerializer(user)
       return Response(serializer.data)
   
   def update(self,request,pk=None):
       user=User.objects.get(id=pk)
       serializer=UserSerializer(user,data=request.data)
       if serializer.is_valid():
           serializer.save()
           return Response(serializer.data)
       return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
   
   def destroy(self,request,pk=None):
       user=User.objects.get(id=pk)
       user.delete()
       return Response(status=status.HTTP_204_NO_CONTENT)
   
class UserViewSetAll(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class=UserSerializer















