"""
URL configuration for project3 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('index',views.index,name='index'),
    path('form',views.form,name='form'),
    path('car_save',views.car_save,name="car_save"),
    path('car_table',views.car_table,name="car_table"),
    path('edit_car/<int:id>',views.edit_car,name="edit_car"),
    path('update_car/<int:id>',views.update_car,name="update_car"),
    path('delete_car/<int:id>',views.delete_car,name="delete_car"),
]
