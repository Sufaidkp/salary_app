from django.urls import path
from . import views

urlpatterns = [
    # Example:
    path('employees/', views.EmployeeListview.as_view(), name='employees-list'),
    path('employees/<int:pk>/', views.EmployeeRetrieveUpdateDestroyView.as_view(), name='employee-update-delete'),
    
    path('exitandentree/', views.ExitAndEntreeListView.as_view(), name='exitandentree-list'),
    path('exitandentree/<int:pk>/', views.ExitAndEntreeRetrieveView.as_view(), name='exitandentree-detail'),
    
    path('leave', views.LeaveListView.as_view(), name='leave-list'),
    path('leave/<int:pk>/', views.LeaveRetrieveUpdateDestroyView.as_view(), name='leave-detail'),
    

]