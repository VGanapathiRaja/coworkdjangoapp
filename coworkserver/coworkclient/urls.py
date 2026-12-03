from django.urls import  path
from .views import Index, Homefunc, Aboutfunc, Contactfunc, Aboutclass
from .views import Homeclass,Aboutclass,Contactclass
from .views import Home,About,Service,Contact

urlpatterns =[
    path('',Index,name='index'),
    path('home/',Homefunc,name='home'),
    path('about/',Aboutfunc,name='about'),
    path('contact/',Contactfunc,name='contact'),

    path('homeclass/',Homeclass.as_view(),name='homeclass'),
    path('aboutclass/',Aboutclass.as_view(),name='aboutclass'),
    path('contactclass/',Contactclass.as_view(),name='contactclass'),

    path('index/',Home,name='index'),
    path('aboutpage/',About,name='aboutpage'),
    path('servicepage/',Service,name='servicepage'),
    path('contactpage/',Contact,name='contactpage'),

]