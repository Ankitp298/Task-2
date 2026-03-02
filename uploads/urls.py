from django.urls import path
from .views import FileUploadView,FileStatusView

urlpatterns = [
    path("",FileUploadView.as_view()),
    path('<int:pk>/status/',FileStatusView.as_view()),
]
