from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import RegisterSerializer
from .models import User
from .tokens import generate_email_token, verify_email_token,generate_password_reset_token, verify_password_reset_token
from .tasks import send_welcome_email

# Create your views here.

class RegisterView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()

            token = generate_email_token(user.email)

            # Async email
            send_welcome_email.delay(user.email,token)

            return Response({
                "message": "User registered",
                "verification_token": token
            })

        return Response(serializer.errors, status=400)

class LoginView(APIView):
    permission_classes = []

    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        user = authenticate(email=email, password=password)

        if not user:
            return Response({"error": "Invalid credentials"}, status=400)

        if not user.is_verified:
            return Response(
                {"error": "Email not verified"},
                status=403
            )

        if not user.is_active:
            return Response(
                {"error": "Account is deactivated"},
                status=403
            )
        
        refresh = RefreshToken.for_user(user)

        return Response({
            "access": str(refresh.access_token),
            "refresh": str(refresh)
        })
    
class VerifyEmailView(APIView):
    permission_classes = []

    def post(self, request):
        token = request.data.get("token")
        email = verify_email_token(token)

        if not email:
            return Response({"error": "Invalid token"}, status=400)

        user = User.objects.get(email=email)
        user.is_verified = True
        user.save()

        return Response({"message": "Email verified"})
    
class PasswordResetView(APIView):
    permission_classes = []

    def post(self, request):
        action = request.data.get("action")

        # Request reset
        if action == "request":
            email = request.data.get("email")

            try:
                user = User.objects.get(email=email)
            except User.DoesNotExist:
                return Response({"error": "User not found"}, status=404)

            token = generate_password_reset_token(email)

            # Async email task
            send_welcome_email.delay(user.id)

            return Response({
                "message": "Password reset token generated",
                "reset_token": token
            })

        # Confirm reset
        elif action == "confirm":
            token = request.data.get("token")
            new_password = request.data.get("new_password")

            email = verify_password_reset_token(token)

            if not email:
                return Response({"error": "Invalid or expired token"}, status=400)

            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()

            return Response({"message": "Password reset successful"})

        return Response({"error": "Invalid action"}, status=400)