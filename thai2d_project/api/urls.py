

from django.urls import path
from . import views

urlpatterns = [
    path('live/', views.live, name='live'),
    path('history/', views.history, name='history'),
    path('history/search/', views.history_search, name='history_search'),
]
