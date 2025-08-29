from django.urls import path
from API.views import *

urlpatterns = [
    path('get/',get_user,name='get_user'),
    path('get/post/',post_user,name='post_user'),
    # path("post/",post,name='post'),
    path('get/<int:id>/',user_detailes,name='user_detailes'),
    # path('get_user/',get_user,name='get_user'),
    path('user/',post_user,name='post_user'),
    path('<int:pk>/',studentclass.as_view(),name='user'),
    path("form/",studentclass1.as_view(),name='user'),
    path("<int:pk>/",studentclass2.as_view(),name='user'),
    path("",get_data,name='get'),
    path("data/",post,name='post')
]
