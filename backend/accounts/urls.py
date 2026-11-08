from django.urls import path

from .views import CsrfView, LoginView, SignupView

# domain/api/auth/~
urlpatterns = [
    path("csrf", CsrfView.as_view()),
    path("signup", SignupView.as_view()),
    path("login", LoginView.as_view())
]