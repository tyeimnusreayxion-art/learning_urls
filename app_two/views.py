from django.shortcuts import render

def app_twotemplates(request):
    return render(request, 'base.html')