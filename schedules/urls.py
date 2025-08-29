from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('save_schedule/', views.save_schedule, name='save_schedule'),
    path('load_schedule/', views.load_schedule, name='load_schedule'),
    path("", views.index, name="index"),            # Ana sayfa
    path("vardiya/", views.vardiya, name="vardiya"),# Vardiya listesi
    path('formlar/', views.formlar, name='formlar'),
    path('arizalar/', views.arizalar, name='arizalar'),
    path('arabalar/', views.arabalar, name='arabalar'),
]

