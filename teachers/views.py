from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def teacher1(request):
    return HttpResponse('Shakhriyor')

def teacher2(request):
    return HttpResponse('Khasanboy')
