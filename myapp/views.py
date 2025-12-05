from django.http import HttpResponse
from django.shortcuts import render
from datetime import date
def home(request):
    return render(request,"home.html")
def about(request):
    return render(request,"about.html")
def contact(request):
    return render(request,"contact.html")
    
# Create your views here.
