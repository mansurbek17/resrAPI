from django.urls import path
from .views import *

urlpatterns = [
    path('employees/statistics/', EmployeeStatisticsView.as_view(), name='employee-statistics'),
    path('employees/statistics/<int:pk>/', EmployeeStatisticsView.as_view(), name='employee-statistics-detail'),

    path('clients/statistics/', ClientStatisticsView.as_view(), name='client-statistics'),
    path('clients/statistics/<int:pk>/', ClientStatisticsView.as_view(), name='client-statistics-detail'),

    path('orders/statistics/<int:pk>/', OrderStatisticsView.as_view(), name='order-statistics-detail'),

]

#     path('orders/statistics/', OrderStatisticsView.as_view(), name='order-statistics'),