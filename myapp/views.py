from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,'home.html')

def aboutus(request):
    return render(request,'aboutus.html')

def gallery(render):
    return render(request,'gallery.html')    

def service(request):
    return render(request,'service.html') 

def contactus(request):
    return render(request,'contactus.html')  
