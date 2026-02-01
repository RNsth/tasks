from .models import Usermodel
from rest_framework import serializers
import re
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=Usermodel
        fields=['id','username','created_at','password','email']
        extra_kwargs = {
            'password': {'write_only': True} 
        }
    def validate_username(self,value):
            if len(value)<2:
                raise serializers.ValidationError("username must be greate than 2 characters")
            return value
    def validate_password(self,value):
            if len(value)<8:
                raise serializers.ValidationError("password must be greater than 8 characters")
            if not re.search(r"[A-Z]", value):
              raise serializers.ValidationError("Password must contain at least one uppercase letter")
            if not re.search(r"[a-z]", value):
              raise serializers.ValidationError("Password must contain at least one lowercase letter")
            if not re.search(r"[0-9]", value):
              raise serializers.ValidationError("Password must contain at least number")
            return value 
    def create(self, validated_data):
        password = validated_data.pop('password')

        user = Usermodel(**validated_data)
        user.set_password(password)   
        user.save()

        return user
class LoginSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data['user'] = {'id': self.user.id,'username': self.user.username,'email': self.user.email,}
        return data
        



