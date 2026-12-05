from django.shortcuts import render
from django.http import HttpResponse
from django.views import  View
# Create your views here.

# function method of output

def Index(request):
    return HttpResponse("Hello, world. Yay! Djangooo")

def Homefunc(request):
    return HttpResponse("Hello, world. Yay! Djangooo function home")

def Aboutfunc(request):
    return HttpResponse("Hello, world. Yay! Djangooo function about")

def Contactfunc(request):
    return HttpResponse("Hello, world. Yay! Djangooo function contact")

# Class call method
class Homeclass(View):
    def get(self, request):
        return HttpResponse("Hello, world. Yay! Djangooo function home class method get")
    def post(self, request):
        return HttpResponse("Hello, world. Yay! Djangooo function class method post method")

class Aboutclass(View):
    def get(self, request):
        return HttpResponse("Hello, world. Yay! Djangooo function about class method")

class Contactclass(View):
    def get(self, request):
        return HttpResponse("Hello, world. Yay! Djangooo function Contact class method")



# Template render
def Home(request):
    Title = "hello Index Page 😇😇😇"
    Trainees = ["Ganapathi","Prem","kalvi","vickey","Dinesh","Logan", "Priya"]
    return render(request,"commontopics/index.html",{"myTitle":Title,"myTrainees":Trainees})
    # return render(request,"index.html", {"Title" : "Hello Home Page 😎😍"})

def About(request):
    datas ={
        "title" : "About page",
        'course' : ["Fullstack","Front end","DB"],
        "trainees" : ["Ganapathi","Prem","kalvi","vickey","Dinesh","Logan", "Priya"],
        "mark" :(34,56,78,90,32,45,59)
    }

    return render(request,"commontopics/about.html",datas)

def Service(request):
    mysevices = ['Home', 'Urban', 'web','Washing']
    # return render(request,"service.html",{"Title":"My service"})
    # return render(request, "service.html", context={"Title": "My service", **mysevices})
    return render(request,"service.html",context={"Title":"My service","service":mysevices})

def Contact(request):
    return render(request,"commontopics/conduct.html")



# Main app content 
def coHome(request):
    return render(request,'coworkapp/index.html')

def  coAbout(request):
    return render(request,'coworkapp/about.html')

def  coService(request):
    return render(request,'coworkapp/service.html')

def  coContact(request):
    return render(request,'coworkapp/contact.html')

def coSignin(request):
    return render(request,'coworkapp/components/signinform.html')

def coCompleteregi(request):
    return render(request,'coworkapp/components/completeregi.html')





