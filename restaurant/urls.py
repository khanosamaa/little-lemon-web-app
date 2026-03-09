from django.urls import path
from .views import MenuView, SingleMenuView, BookingView, register, index

urlpatterns = [
    path('', index),
    path('api/menu/', MenuView.as_view()),
    path('api/menu/<int:pk>/', SingleMenuView.as_view()),
    path('api/bookings/', BookingView.as_view()),
    path('api/registration/', register),
]