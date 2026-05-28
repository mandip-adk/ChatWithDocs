from django.urls import path
from .views import upload_document, chat_view

urlpatterns = [
    path('', upload_document, name='upload_document'),
    path('chat/', chat_view, name='chat'),
]
