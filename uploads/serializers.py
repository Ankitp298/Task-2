from rest_framework import serializers
from .models import UploadedFile
import hashlib


class UploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = UploadedFile
        fields = ["id", "file", "status", "result"]
        read_only_fields = ["status", "result"]
    def validate_file(self, file):
        # Size validation
        if file.size > 5 * 1024 * 1024:
            raise serializers.ValidationError("File too large (max 5MB).")

        # Extension validation
        if not file.name.lower().endswith((".csv", ".pdf")):
            raise serializers.ValidationError("Only CSV and PDF allowed.")

        return file

    def create(self, validated_data):
        file = validated_data["file"]

        file_content = file.read()
        file_hash = hashlib.sha256(file_content).hexdigest()

        if UploadedFile.objects.filter(file_hash=file_hash).exists():
            raise serializers.ValidationError("Duplicate file.")

        file.seek(0)

        return UploadedFile.objects.create(
            file=file,
            file_hash=file_hash,
            status="PENDING"
        )