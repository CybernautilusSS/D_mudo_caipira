from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("<h1> Madame teia é mto ruim crias </h1>")
   
def contato(request):
   return HttpResponse("<p> telefone:(21)96756-8323</p><p> Email: Leorodrigues78@gmail.com.br</p>")
 