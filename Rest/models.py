from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    summary = models.CharField(max_length=255)
    content = models.TextField()
    postal_image = models.ImageField(upload_to='posts/', null=True, blank=True)
    image = models.ImageField(upload_to='images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
