from rest_framework import serializers
from .models import Employee

class Regisgterserializer(serializers.ModelSerializer):
    class Meta:
        model=Employee
        fields=['username','email','password','department','salary','image']
        extra_kwargs={
            'password':{'write_only':True},
        }

    def validate_password(self,value):
        if len(value)<8:
            raise serializers.ValidationError("Password Must have 8 charector")
        return value
    
    def validate_email(self,value):
        if '@' not in value or not value.endswith('.com'):
            raise serializers.ValidationError("Email format is not acceptable!")
        return value

    
    def create(self, validated_data):
        password=validated_data.pop('password')

        user=Employee.objects.create(**validated_data)
        user.set_password(password)
        user.save()
        return user
        
    
class Loginserializer(serializers.Serializer):
    username=serializers.CharField()
    password=serializers.CharField(write_only=True)

    