from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Bujji! 🚀 Your Django app is running inside venv.")

