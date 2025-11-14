from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('themes/', views.themes, name='themes'),
    path('blue/', views.blue, name='blue'),
    path('dark/', views.dark, name='dark'),
    path('pink/', views.pink, name='pink'),
    path('tale/', views.tale, name='tale'),
    path('customize/', views.customize, name='customize'),
    path('run_blue/', views.run_blue, name='run_blue'),
    path('run_dark/', views.run_dark, name='run_dark'),
    path('run_pink/', views.run_pink, name='run_pink'),
    path('run_tale/', views.run_tale, name='run_tale'),
    path('screenshots/', views.screenshots, name='screenshots'),
    path('skills/', views.skills, name='skills'),
    path('run_skills/', views.run_skills, name='run_skills'),
]