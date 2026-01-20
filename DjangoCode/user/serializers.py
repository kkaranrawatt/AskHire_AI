from rest_framework import serializers
from django.contrib.auth import get_user_model, get_user
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate


User = get_user_model()


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only = True, required = True, validators = [validate_password])
    confirm_password = serializers.CharField(write_only = True, required =True)


    class Meta:
        model = User
        fields = ('username', 'email','first_name','last_name', 'password', 'confirm_password', 'phone_number','role')

    def validate(self, attrs):
        if attrs ['password'] != attrs['confirm_password']:
            raise serializers.ValidationError({"password":"password field does not match"})
        return attrs

    def create(self, validated_data):
        
        user = User.objects.create_user(
            email = validated_data['email'],
            username = validated_data['username'],
            first_name = validated_data['first_name'],
            last_name = validated_data['last_name'],
            phone_number = validated_data['phone_number'],
            role = validated_data['role'],
        )

        user.set_password(validated_data['password'])
        user.save()
        return user


class UserLoginSerializer(serializers.ModelSerializer):
    email = serializers.CharField(write_only = True, required = True)
    password = serializers.CharField(write_only = True, required = True, validators = [validate_password])

    class Meta:
        model = User
        fields = ('email', 'password')

    def validate(self, attrs):
        user = authenticate(email = attrs['email'],  password = attrs['password'])
        if not user:
            raise serializers.ValidationError({'message':"invalid credentials"})
        attrs['user']= user
        return attrs

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role', 'phone_number', 'experience_years', 'skills', 'resume', 'profile_picture')
        read_only_fields = ('id', 'email', 'username', 'role')
    
