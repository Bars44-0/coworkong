from django.urls import path
from .views import CarListCreateView, CarDetailView, BookingListCreateView, BookingDetailView

urlpatterns = [
    path('', CarListCreateView.as_view(), name='car-list'),
    path('<int:pk>/', CarDetailView.as_view(), name='car-detail'),
    path('bookings/', BookingListCreateView.as_view(), name='booking-list'),
    path('bookings/<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),
]
