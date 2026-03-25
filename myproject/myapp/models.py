from django.db import models

# Create your models here.
class Member(models.Model):
    fname = models.CharField(max_length=100)
    lname = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    contact = models.CharField(max_length=15)   
    

    def __str__(self):
        return self.fname + " " + self.lname    