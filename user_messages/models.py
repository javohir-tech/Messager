from django.db import models
from django.urls import reverse

class UserMessages(models.Model) :
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    tel_numer = models.CharField(max_length= 30,unique=True)
    email_address = models.EmailField(max_length=150, unique=True)
    message = models.TextField(max_length=200)

    def __str__(self):
        return self.first_name
    
    def get_absolute_url(self):
        return reverse("user_messages")