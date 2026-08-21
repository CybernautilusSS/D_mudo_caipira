from django.shortcuts import render


# Create your views here.
def home(request):    return render(request,'index.html',name='home')
   
def contato(request):
    return render(request, 'contatos.html', name='contato') 