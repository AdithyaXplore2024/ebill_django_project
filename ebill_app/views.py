from django.shortcuts import render, redirect
from .models import Customer, Bill

def index(request):
    return render(request, 'ebill_app/index.html')

def add_customer(request):
    if request.method == 'POST':
        Customer.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            contact=request.POST['contact']
        )
        return redirect('index')
    return render(request, 'ebill_app/add_customer.html')

def generate_bill(request):
    customers = Customer.objects.all()
    if request.method == 'POST':
        Bill.objects.create(
            customer=Customer.objects.get(id=request.POST['customer']),
            amount=request.POST['amount']
        )
        return redirect('view_bills')
    return render(request, 'ebill_app/generate_bill.html', {'customers': customers})

def view_bills(request):
    bills = Bill.objects.all()
    return render(request, 'ebill_app/view_bills.html', {'bills': bills})
