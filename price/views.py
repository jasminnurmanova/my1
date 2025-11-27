from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def price(request):
    return HttpResponse('150$')

def skidka(request):
    return HttpResponse('20%')
