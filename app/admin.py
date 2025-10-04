from django.contrib import admin
from .models import Employee, Clint, Product, Order


admin.site.register(Employee)
admin.site.register(Clint)  
admin.site.register(Product)
admin.site.register(Order)

# Register your models here.
