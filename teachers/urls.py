from django.urls import path
from .views import teacher1,teacher2

urlpatterns=[
    path('teacher1/',teacher1),
    path('teacher2/', teacher2)
]