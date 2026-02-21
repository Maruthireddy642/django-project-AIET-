from django.shortcuts import render

def index(request):
    return render(request, "index.html")

def aiml_ds(request):
    return render(request, "AIML-DS.html")   # underscore

def civil(request):
    return render(request, "CIVIL.html")

def cse_ise(request):
    return render(request, "CSE-ISE.html")   # underscore

def ece(request):
    return render(request, "ECE.html")

def eee(request):
    return render(request, "EEE.html")

def firstyear(request):
    return render(request, "firstyear.html")

def mech(request):
    return render(request, "MECH.html")
