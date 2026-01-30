from django.db import models
from django.contrib.auth.models import User


class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=254)
    Number=models.IntegerField()
    
class Job(models.Model):
    title=models.CharField(max_length=200)
    description=models.TextField()
    company=models.CharField(max_length=100)
    location=models.CharField(max_length=100)
    salary=models.CharField(max_length=50,blank=True)
    posted_by=models.DateTimeField(auto_now_add=True)
    created_at=models.ForeignKey(User,on_delete=models.CASCADE)

class Application(models.Model):
    STATUS_CHOICES=[
        ('pending','pending'),
        ('shortlisted','shortlisted'),
        ('rejected','rejected'),
        ('hired','hired'),
    ]
    job=models.ForeignKey(Job,on_delete=models.CASCADE)
    application=models.ForeignKey(User,on_delete=models.CASCADE)
    status=models.CharField(max_length=20,choices=STATUS_CHOICES,default='pending')
    applied_on=models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    