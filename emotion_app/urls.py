from django.urls import path
from . import views

app_name = 'emotion_app'

urlpatterns = [
    path('', views.home, name='home'),
    path('detect/', views.detect_emotion, name='detect'),
    path('process/', views.process_image, name='process_image'),
    path('history/', views.history, name='history'),
    path('about/', views.about, name='about'),
]
