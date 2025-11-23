from django.urls import path
from .views import hello_view_inJSON, hello_view_inHttp, hello_view_inHTML

urlpatterns = [
    path("hello_view_inJSON/", hello_view_inJSON),   # Whenever this endpoint arrives in the api/ folder, route to the view function.
    path("hello_view_inHttp/", hello_view_inHttp),
    path("hello_view_inHTML/", hello_view_inHTML),
]
