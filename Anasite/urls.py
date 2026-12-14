
from django.urls import path
from Anasite.views import * 
from .import views

app_name = 'Anasite'
urlpatterns = [
    path('test/',test_view,name='test'),
    path('',index_view,name='index' ),
    path('about/',about_view),
    path('contact/',contact_view,name ="contact"),
    path('newsletter',newsletter_view,name ="newsletter"),
  
    ]
