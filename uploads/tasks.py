from celery import shared_task
from .models import UploadedFile
import time

@shared_task
def process_file(file_id):
    file_obj = UploadedFile.objects.get(id=file_id)

    file_obj.status = "PROCESSING"
    file_obj.save()

    # Simulated processing

    time.sleep(5)

    file_obj.status = "COMPLETED"
    file_obj.result = "File processed successfully"
    file_obj.save()