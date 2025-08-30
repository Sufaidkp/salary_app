
from django.db import models
from django.contrib.auth.models import AbstractUser

class LoginDetails(AbstractUser):
    mobile_no = models.CharField(max_length=10)
    # employee_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    

class Employee(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=60)
    join_date = models.DateField()
    salary_per_hour = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    is_active = models.BooleanField(default=True)
    
class ExitAndEntree(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    day = models.DateTimeField()
    entree_time = models.TimeField()
    exit_time = models.TimeField()
    name = models.CharField(max_length=100)
    
class Leave(models.Model):
    
    LEAVE_TYPE_CHOICES={
        ('PL', 'Paid Leave'),
        ('UL', 'Unpaid Leave'),
        ('SL', 'Sick Leave'),
    }
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    date = models.DateField()
    leave_type = models.CharField(max_length=2, choices=LEAVE_TYPE_CHOICES, default='UL')
    reason = models.TextField(blank=True, null=True)
    

    