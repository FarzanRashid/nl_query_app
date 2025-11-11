from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home, name='home'),
    path('ask/', views.ask, name='ask'),
    path('result/', views.result_page, name='result'),
]
