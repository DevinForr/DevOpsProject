from django.db import models

class Student(models.Model):
    PROGRAM_CHOICES = [
        ('cloud', 'Cloud Computing'),
        ('ai', 'AI & Machine Learning'),
        ('its', 'Information Technology'),
        ('acct', 'Accounting'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    program = models.CharField(max_length=50, choices=PROGRAM_CHOICES)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"