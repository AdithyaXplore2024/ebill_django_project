from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('add-customer/', views.add_customer, name='add_customer'),
    path('generate-bill/', views.generate_bill, name='generate_bill'),
    path('view-bills/', views.view_bills, name='view_bills'),
]
