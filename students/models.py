from django.core.validators import RegexValidator
from django.db import models

# Create your models here.

class Student(models.Model):
    student_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(
        max_length=10,
        validators=[
            RegexValidator(
                regex=r'^[0-9]{10}$',
                message='Phone number must contain exactly 10 digits.'
            )
        ]
    )
    course = models.CharField(max_length=100)
    address = models.TextField()

    def __str__(self):
        return self.name