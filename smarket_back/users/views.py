from django.http import HttpResponse
#we dont want to render here, we will use react 
def home(request):
    return HttpResponse("Here will be the users home page.")
# Create your views here.
