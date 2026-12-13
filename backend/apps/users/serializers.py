from rest_framework import serializers
from .models import User
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import get_user_model
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

User = get_user_model()

class UsermanagmentSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password])
    
    class Meta:
        model = User
        # fields used in user managment
        fields = ["id", "username", "first_name", "last_name", "email", "phone", "role", "password", "is_active", "is_staff", "is_superuser", "created_at"]

        # Don't allow user to set these fields directly
        read_only_fields = ["id", "created_at"]
        
        def validate_email(self, value):
            value = value.strip().lower()
            if User.objects.filter(email=value).exists():
                raise serializers.ValidationError("Email is already in use.")
            return value
        
        def create(self, validated_data):
            password = validated_data.pop('password', None)
            
            user = User(**validated_data)
            
            if password:
                user.set_password(password)
            else:
                user.set_unusable_password()
            
            user.save()
            return user
        
        def update(self, instance, validated_data):
            password = validated_data.pop('password', None)
            
            for field, value in validated_data.items():
                setattr(instance, field, value)
                
            if password:
                instance.set_password(password)
            instance.save()
            return instance
        
class RegisterSerializer(serializers.ModelSerializer):
    #which accept p/w but not return in response
    password = serializers.CharField(write_only=True, validators=[validate_password])
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'phone', 'role']
        
        read_only_fields = ['id']
        
    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Email is already in use.")
        return value

    def create (self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            phone=validated_data.get('phone', ''),
            role=validated_data.get('role', 'USER')
        )
        return user
    
class LoginSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        data.update({'user': {
            'id': self.user.id,
            'username': self.user.username,
            'email': self.user.email,
            'phone': self.user.phone,
            'role': self.user.role,
        }})
        return data
    
class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()
    
    def validate(self, attrs):
        self.token = attrs['refresh']
        return attrs
    
    def save(self, **kwargs):
        try:
            # Blacklist the refresh token
            from rest_framework_simplejwt.tokens import RefreshToken
            token = RefreshToken(self.token)
            token.blacklist()
        except Exception as e:
            raise serializers.ValidationError("Invalid token or token already blacklisted.")