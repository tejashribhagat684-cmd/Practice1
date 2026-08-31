from django.shortcuts import render

# Create your views here.
def addtocard(request):
    return render(request, 'addtocard.html')