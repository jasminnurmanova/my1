from django.urls import path
from .views import price,skidka

urlpatterns=[
    path('price/',price),
    path('skidka/', skidka)
]