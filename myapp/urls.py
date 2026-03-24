from django.urls import path
from myapp import views


urlpatterns=[
     path('',views.home, name='my_home'),
     path(',about/',views.aboutus, name='my_about'),
     path(',gallery/',views.gallery, name='my_gallery'),
     path(',service/',views.service, name='my_service'),
     path(',contact/',views.contactus, name='my_contact')


]