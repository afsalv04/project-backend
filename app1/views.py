from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def members(request):
    return HttpResponse("Hello World")


def afsal(request):
    return HttpResponse("hello Afsal")


def  index(request):
    return render (request,"index.html")

def login(request):
    return render (request,"login.html")

def signup(request):
    return render (request,"signup.html")

def shop(request):
    return render (request,"shop.html")

def services(request):
    return render (request,"services.html")

def contactus(request):
    return render (request,"contactus.html")

def checkout(request):
    return render (request,"checkout.html")

def cart(request):
    return render (request,"cart.html")

def singleproduct(request):
    return render (request,"singleproduct.html")

def thankyou(request):
    return render (request,"thankyou.html")

def about(request):
    return render (request,"about.html")