from django.urls import path

from .views import CsrfView, LoginView, SignupView, LogoutView, MeView

# domain/api/auth/~
urlpatterns = [
    path("csrf", CsrfView.as_view()),
    path("signup", SignupView.as_view()),
    path("login", LoginView.as_view()),
    path("logout", LogoutView.as_view()),
    path("me", MeView.as_view())
]