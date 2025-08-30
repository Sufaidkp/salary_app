from rest_framework import serializers
from salary_app.models import (
    Employee,
    ExitAndEntree,
    Leave,
    LoginDetails,
)

class ExitandEntreeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExitAndEntree
        fields = '__all__'
        
class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
        
class LeaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Leave
        fields = '__all__'
        
class LoginDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginDetails
        fields = '__all__'
        
