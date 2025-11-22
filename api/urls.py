from django.urls import path
from .views import hello

urlpatterns = [
    path("hello/", hello),   # Whenever this endpoint arrives in the api/ folder, route to the "hello" view function.
]
