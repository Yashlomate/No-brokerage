from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('listing/<int:pk>/', views.listing_detail, name='listing_detail'),
    path('sell/', views.create_listing, name='create_listing'),
    path('buy/<int:pk>/', views.buy_listing, name='buy_listing'),
    path('purchase/success/<int:pk>/', views.purchase_success, name='purchase_success'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('listing/<int:pk>/delete/', views.delete_listing, name='delete_listing'),
    path('listing/<int:pk>/sold/', views.mark_sold, name='mark_sold'),
]
