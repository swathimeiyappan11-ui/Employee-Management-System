from django.db import models
from django.utils import timezone

class Employee(models.Model):
    Emp_Name = models.CharField(max_length=20)
    Emp_Id = models.IntegerField()
    Emp_Desiganation = models.CharField(max_length=30)
    Emp_Qualification = models.CharField(max_length=40)
    Year_of_Experiance = models.IntegerField()
    Emp_Moblie_No = models.IntegerField()
    Emp_Email_Id = models.EmailField(null=True, blank=True)
    Emp_Salary = models.IntegerField(default=0)
    Emp_Joining_Date = models.DateField(default=timezone.now)
    Gender = models.CharField(max_length=10)

def __str__(self):
    return self.Emp_Name


