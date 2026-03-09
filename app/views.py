from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def jinjaprint(request):
    d={'name':'vijji','age':89}
    return render(request,'jinjaprint.html',d)
