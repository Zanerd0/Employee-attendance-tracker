from django.contrib.auth.models import AbstractUser
from django.db import models

# Choices for user roles
USER_ROLES = (
    ('IT', 'IT'),
    ('HR', 'HR'),
    ('MGMT', 'Management'),
)

# Custom user model with a role field
class CustomUser(AbstractUser):
    role = models.CharField(max_length=10, choices=USER_ROLES)

    def __str__(self):
        return f"{self.username} ({self.role})"

# Employee model connected to a user
class Employee(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.department}"

# Attendance model tracking presence
class Attendance(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    date = models.DateField()
    status = models.CharField(max_length=10, choices=(('Present', 'Present'), ('Absent', 'Absent')))

    class Meta:
        unique_together = ('employee', 'date')

    def __str__(self):
        return f"{self.employee.user.username} - {self.date} - {self.status}"
