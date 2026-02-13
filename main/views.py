from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def index(request):
    return HttpResponse("Привет, это главная страница!")

def about(request):
    return HttpResponse("Страница обо мне.")

def contact(request):
    return HttpResponse("Контакты: example@mail.ru")