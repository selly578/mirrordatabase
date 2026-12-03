from django.http import HttpRequest
from django.shortcuts import render,redirect
from api.models import MasterCIF
from .forms import MasterCIFform

# Create your views here.

def index(request: HttpRequest):
    form = MasterCIFform()
    if request.method == 'POST':
        form = MasterCIFform(request.POST)
        if form.is_valid():
            return redirect('index')

    return render(request,'index.html',{'form': form})

