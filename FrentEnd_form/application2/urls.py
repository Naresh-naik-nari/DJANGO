from . import views
from django.urls import path

urlpatterns = [
    path('form/',views.fromData),
    path('sample/',views.sampleData),
    path("post/<int:id>/",views.post,name="post"),
    path("<int:id>/",views.google,name="google"),
]
