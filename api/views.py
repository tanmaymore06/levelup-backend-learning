# from django.shortcuts import render
from django.http import JsonResponse, HttpResponse

# Create your views here.
def hello_view_inJSON(request):
  return JsonResponse({"messege" : "Hello from Django"})

def hello_view_inHttp(request):
  return HttpResponse("Hello from Django")