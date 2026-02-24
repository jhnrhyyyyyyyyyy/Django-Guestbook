from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_messages, name='all_messages'),
    path('<int:id>/', views.single_message, name='single_message'),
]