from django.urls import path
from .views import MessagesListView , CreateMessageView

urlpatterns = [
    path('' , CreateMessageView.as_view() , name='home'),
    path('user_messages/', MessagesListView.as_view() , name='user_messages')
]


