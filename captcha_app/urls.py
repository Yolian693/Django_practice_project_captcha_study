from django.urls import path
from . import views

app_name = "captcha_app"

urlpatterns = [
    path('login/', views.login, name="login"),
    path('captcha/', views.captcha_img, name="captcha"),
    path('logout/', views.logout, name="logout"),
    path('', views.index, name="index"),
]
