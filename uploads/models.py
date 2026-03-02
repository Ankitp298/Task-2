from django.db import models

# Create your models here.
class UploadedFile(models.Model):
    file = models.FileField(upload_to="uploads/")
    file_hash = models.CharField(max_length=64, unique=True)
    status = models.CharField(
        max_length=20,
        default="PENDING"
    )
    result = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.id} - {self.status}"