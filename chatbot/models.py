from django.db import models
from django.core.validators import FileExtensionValidator


class Document(models.Model):
    title = models.CharField(max_length=255)
    file = models.FileField(
        upload_to='pdfs/',
        validators=[
            FileExtensionValidator(
                allowed_extensions=['pdf']
            )
        ])
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class ChatMessage(models.Model):
    question = models.TextField()
    answer = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question[:50]

