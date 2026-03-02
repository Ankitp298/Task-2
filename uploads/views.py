from django.shortcuts import render
import hashlib
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import UploadedFile
from .serializers import UploadSerializer
from .tasks import process_file

# Create your views here.
class FileUploadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = UploadSerializer(data=request.data)

        if serializer.is_valid():
            upload = serializer.save()

            process_file.delay(upload.id)

            return Response({
                "message": "File uploaded",
                "id": upload.id
            })

        return Response(serializer.errors, status=400)
    
class FileStatusView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            file_obj = UploadedFile.objects.get(id=pk)
        except UploadedFile.DoesNotExist:
            return Response({"error": "Not found"}, status=404)

        return Response({
            "status": file_obj.status,
            "result": file_obj.result
        })