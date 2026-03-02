from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('', views.index),
    path('reg', views.reg ,name="reg"),
    path('login/', views.login),
    path('dashboard', views.dashboard),
    path('editMovie', views.editMovie),
    path('home', views.home, name="home"),
    path('singlePage', views.singlePage,name="singlePage"),

    
    path('buy/<int:movie_id>/', views.buy_now),
    path('payment-success/', views.payment_success),
    path('my_booking/', views.mybooking, name="my_booking"),

    path('editProfile', views.editProfile),
    path('forgotPassword', views.forgotPassword,name="forgotPassword"),
    path('verifyOtp', views.verifyOtp),
    path('updatePassword', views.updatePassword),
    path('logout', views.logout, name="logout"),

    # NEW MOVIES PAGE
    path('about/', views.about, name="about"),
    path('contact/', views.contact, name="contact"),
    path('offers/', views.offers, name="offers"),

]
