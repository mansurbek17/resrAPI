from django.db.models import Sum
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import *
from drf_yasg.utils import swagger_auto_schema
from .serializers import *


class EmployeeStatisticsView(APIView):
    swagger_auto_schema(request_body=EmployeeSerializer)
    def get(self, request, pk=None):
        month = request.GET.get("month")
        year = request.GET.get("year")

        qs = Order.objects.all()
        if month and year:
            qs = qs.filter(created_at__month=month, created_at__year=year)

        if pk:  # bitta xodim statistikasi
            orders = qs.filter(employee_id=pk)
            employee = Employee.objects.get(id=pk)
            data = {
                "employee": employee.full_name,
                "clients_count": orders.values("client").distinct().count(),
                "products_count": orders.aggregate(total=Sum("quantity"))["total"] or 0,
                "total_sales": orders.aggregate(Sum("total_amount"))["total_amount__sum"] or 0,
            }
            return Response(data)

        # barcha xodimlar statistikasi
        results = []
        for emp in Employee.objects.all():
            orders = qs.filter(employee=emp)
            results.append({
                "employee": emp.full_name,
                "clients_count": orders.values("client").distinct().count(),
                "products_count": orders.aggregate(total=Sum("quantity"))["total"] or 0,
                "total_sales": orders.aggregate(Sum("total_amount"))["total_amount__sum"] or 0,
            })
        return Response(results)


class ClientStatisticsView(APIView):
    swagger_auto_schema(request_body=ClintSerializer)
    def get(self, request, pk=None):
        month = request.GET.get("month")
        year = request.GET.get("year")

        qs = Order.objects.all()
        if month and year:
            qs = qs.filter(created_at__month=month, created_at__year=year)

        if pk:  # bitta mijoz statistikasi
            orders = qs.filter(client_id=pk)
            client = Clint.objects.get(id=pk)
            data = {
                "client": client.full_name,
                "orders_count": orders.count(),
                "products_count": orders.aggregate(total=Sum("quantity"))["total"] or 0,
                "total_spent": orders.aggregate(Sum("total_amount"))["total_amount__sum"] or 0,
            }
            return Response(data)

        # barcha mijozlar statistikasi
        results = []
        for cl in Clint.objects.all():
            orders = qs.filter(client=cl)
            results.append({
                "client": cl.full_name,
                "orders_count": orders.count(),
                "products_count": orders.aggregate(total=Sum("quantity"))["total"] or 0,
                "total_spent": orders.aggregate(Sum("total_amount"))["total_amount__sum"] or 0,
            })
        return Response(results)

class OrderStatisticsView(APIView):
    swagger_auto_schema(request_body=OrderSerializer)
    def get(self, request, pk):
        order = Order.objects.get(id=pk)
        data = {
            "id": order.id,
            "date": order.created_at,
            "client_name": order.client.full_name,
            "employee_name": order.employee.full_name,
            "product_name": order.product.name,
            "quantity": order.quantity,
            "total_amount": order.total_amount,
        }
        return Response(data)
