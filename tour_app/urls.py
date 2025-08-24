from django.urls import path
from . import views

app_name = 'tour_app'

urlpatterns = [
    path('', views.index, name='index'),
    path('package/<int:package_id>/', views.package_detail, name='package_detail'),
    path('whatsapp/<int:package_id>/', views.whatsapp_redirect, name='whatsapp_redirect'),
    path('contact/submit/', views.contact_form_submit, name='contact_form_submit'),
    path('search/', views.search_packages, name='search_packages'),
]
