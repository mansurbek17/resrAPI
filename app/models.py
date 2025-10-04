from django.db import models

# Create your models here.


class Employee(models.Model):
    bithdate = models.DateField()
    full_name = models.CharField(max_length=100)
    addit_infor = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.full_name


class Clint(models.Model):
    full_name = models.CharField(max_length=100)
    addit_infor = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.full_name
    
class Product(models.Model):
    name = models.CharField(max_length=100)
    sku = models.CharField(max_length=100, blank=True, null=True)

    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    
class Order(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    client = models.ForeignKey(Clint, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def __str__(self):
        return f"Buyurtma #{self.id} - {self.client.full_name} - {self.product.name if self.product else 'Mahsulot yo‘q'} x {self.quantity} = {self.total_amount} UZS"
    