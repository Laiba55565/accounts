from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profiles/', views.profile_list, name='profile_list'),
    path('profiles/update/<int:pk>/', views.profile_update, name='profile_update'),
    path('profiles/delete/<int:pk>/', views.profile_delete, name='profile_delete'),
]