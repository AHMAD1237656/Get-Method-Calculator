from django.urls import path
from . import views

urlpatterns = [
    path('', views.get_calculator_view),
    path('get-calc/', views.get_calculator_view),
]
