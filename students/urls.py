from django.urls import path
from .views import student1,student2

urlpatterns=[
    path('student1/',student1),
    path('student2/', student2)
]