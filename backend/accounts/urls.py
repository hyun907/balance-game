from django.urls import path

from .views import CsrfView, LoginView

urlpatterns = [
    path("csrf", CsrfView.as_view()),
    path("login", LoginView.as_view())
]