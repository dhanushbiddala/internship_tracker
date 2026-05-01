from django.urls import path

from . import views

urlpatterns = [
    path('', views.list_applications, name='list_applications'),
    path('applications/add/', views.create_application, name='create_application'),
    path('applications/<int:pk>/edit/', views.update_application, name='update_application'),
    path('applications/<int:pk>/delete/', views.delete_application, name='delete_application'),
    path('report/', views.report, name='report')
]
