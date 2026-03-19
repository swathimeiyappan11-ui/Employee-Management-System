from django.shortcuts import render,redirect,get_object_or_404
from .models import Employee
from .forms import EmployeeForm

def create(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('display')
    else:
        form = EmployeeForm()
    return render(request, 'create.html', {'form': form})

def display(request):
    employees = Employee.objects.all()
    return render(request, 'display.html', {'employees': employees})

def update(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('display')
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'update.html', {'form': form})

def delete(request, id):
    employee = get_object_or_404(Employee, id=id)
    if request.method == 'POST':
        employee.delete()
        return redirect('display')
    return render(request, 'delete.html', {'employee': employee})