from django.urls import path
from . import views

urlpatterns = [
    path('',                views.index,          name='index'),
    path('booking/',        views.booking,         name='booking'),
    path('contact/',        views.contact,         name='contact'),
    path('admin-panel/',    views.admin_panel,     name='admin_panel'),
    path('delete/<int:id>/',views.delete_booking,  name='delete_booking'),
]