from django.shortcuts import render
from admin_app import *
from admin_app.models import *
# Create your views here.


def user_index(request):
    data=cars.objects.all()
    return render(request,'user_index.html',{'data':data})