from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('clients/add/', views.add_client, name='add_client'),
    path('clients/', views.client_list, name='client_list'),

    path('drivers/add/', views.add_driver, name='add_driver'),
    path('drivers/', views.driver_list, name='driver_list'),
    path('drivers/deals/', views.driver_deals, name='driver_deal'),
    path('deals/', views.deal_list, name='deal_list'),

    path('deal/accept/<int:deal_id>/', views.accept_deal, name='accept_deal'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('driver/login/', views.driver_login_view, name='driver_login'),




    path('deal/add/', views.add_deal, name='add_deal'),
]
