from django.shortcuts import render
from django.views.generic import ListView
from django.views.generic.edit import CreateView
from .models import UserMessages


class MessagesListView(ListView):
    model = UserMessages
    template_name = "messages.html"
    context_object_name = 'xabarlar'


class CreateMessageView(CreateView):
    model = UserMessages
    template_name = "sendMessage.html"
    fields = ["first_name", "last_name", "tel_numer", "email_address", "message"]


# Create your views here.
