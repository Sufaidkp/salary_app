from django.shortcuts import render

from rest_framework.permissions import (
    IsAuthenticated,
    AllowAny
)

from .serializers import (
    ExitandEntreeSerializer,
    LoginDetailSerializer,
    LeaveSerializer,
    EmployeeSerializer,
)
from .models import (
    ExitAndEntree,
    Leave,
    LoginDetails,
    Employee
)

from rest_framework.generics import (
    RetrieveAPIView,
    CreateAPIView,
    UpdateAPIView,
    ListAPIView,
    DestroyAPIView,
    RetrieveUpdateDestroyAPIView,
    ListCreateAPIView,
    RetrieveDestroyAPIView
    
)

class EmployeeListview(ListAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    # permission_classes = [IsAuthenticated]
    
class EmployeeRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    
class ExitAndEntreeListView(ListAPIView):
    queryset = ExitAndEntree.objects.all()
    serializer_class = ExitandEntreeSerializer
    permission_classes = [AllowAny]

class ExitAndEntreeRetrieveView(RetrieveUpdateDestroyAPIView):
    queryset = ExitAndEntree.objects.all()
    serializer_class = ExitandEntreeSerializer
    permission_classes = [IsAuthenticated]
    
class LeaveListView(ListAPIView):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer
    permission_classes = [AllowAny]
    
class LeaveRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    queryset = Leave.objects.all()
    serializer_class = LeaveSerializer
    permission_classes = [AllowAny]
    