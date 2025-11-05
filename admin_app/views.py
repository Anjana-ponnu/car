from django.shortcuts import render,redirect,get_object_or_404
from . models import*
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError

# Create your views here.

def index(request):
    return render(request,'index.html')

def form(request):
    return render(request,"form.html")

def car_save(request):
    if request.method =="POST":
        name=request.POST.get('name')
        price=request.POST.get('price')
        features=request.POST.get('features')
        images=request.FILES.get('images')
        data=cars(name=name,price=price,features=features,images=images)
        data.save()
    return redirect("form")

def car_table(request):
    data=cars.objects.all()
    return render(request,'car_table.html',{'data':data})


def edit_car(request,id):
    data=cars.objects.filter(id=id)
    return render(request,'update_car.html',{'data':data})

def update_car(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        price=request.POST.get('price')
        features=request.POST.get('features')
        try:
            img_c=request.FILES['images']
            fs=FileSystemStorage('/images')
            fs.save(img_c.name,img_c)
            up_img= "images/"+ img_c.name
        except MultiValueDictKeyError:
            up_img=cars.objects.get(id=id).images
    cars.objects.filter(id=id).update(name=name,price=price,features=features,images=up_img)
    return redirect('car_table')   

# from django.shortcuts import render, redirect, get_object_or_404
# from django.core.files.storage import FileSystemStorage
# from .models import cars   # make sure model name is correct

# def edit_car(request, id):
#     car = get_object_or_404(cars, id=id)  # fetch the car
#     return render(request, 'update_car.html', {'car': car})


# def update_car(request, id):
#     car = get_object_or_404(cars, id=id)  # fetch the existing record

#     if request.method == "POST":
#         car.name = request.POST.get('name')
#         car.price = request.POST.get('price')
#         car.features = request.POST.get('features')

#         if 'image' in request.FILES:  # check if new image uploaded
#             car.images = request.FILES['image']

#         car.save()   # ✅ save updates
#         return redirect('car_table')

#     return render(request, 'update_car.html', {'car': car})






# def update_car(request, id):
#     car = get_object_or_404(cars, id=id)   # make sure veg exists

#     if request.method == "POST":
#         name = request.POST.get('name')
#         price = request.POST.get('price')
#         features=request.POST.get('features')

#         # Update normal fields
#         car.name = name
#         car.price = price
#         car.features = features

#         # Handle image safely
#         if request.FILES.get('image'):   # only update if new image uploaded
#             img_c = request.FILES['image']
#             fs = FileSystemStorage()
#             filename = fs.save(img_c.name, img_c)
#             car.image = filename

#         car.save()   # save updates

#     return redirect('car_table')

def delete_car(request ,id):
    cars.objects.filter(id=id).delete()
    return redirect('car_table')

