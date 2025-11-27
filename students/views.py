from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def student1(request):
    return HttpResponse('Jasmin')

def student2(request):
    return HttpResponse('Qulpinoy')
