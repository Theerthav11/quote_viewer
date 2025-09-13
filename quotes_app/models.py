# quotes_app/models.py
from django.db import models

class Quote(models.Model):
    content = models.TextField()
    author = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.content[:50]} — {self.author}"

