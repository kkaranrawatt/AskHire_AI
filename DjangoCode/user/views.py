from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserRegisterSerializer, UserLoginSerializer, UserProfileSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken

# Create your views here.


class UserRegisterView(APIView):
    permission_classes = [AllowAny]
    def post(self, req):
        try:
            serializer = UserRegisterSerializer(data = req.data)
            if serializer.is_valid():
                serializer.save()
                return Response({'message':"user Register successfully"}, status= status.HTTP_201_CREATED)
            return Response(serializer.error_messages, status= status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            print('Error:🚨🚨🚨🚨', e)
            return Response({'error': str(e)}, status= status.HTTP_400_BAD_REQUEST)
        

class UserLoginView(APIView):
    permission_classes = [AllowAny]
    def post(self, req):
        try:
            serializer = UserLoginSerializer(data = req.data)
            if serializer.is_valid():
                user = serializer.validated_data['user']
                refresh=RefreshToken.for_user(user)

                return Response({
                    "refresh": str(refresh),
                    "access": str(refresh.access_token)
                })
        except Exception as e:
            print('Error:🚨🚨🚨🚨', e)

            return Response(serializer.error_messages, status= status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_profile_view(req):
    try:
        user = req.user
        serializer = UserProfileSerializer(user)
        return Response(serializer.data, status= status.HTTP_200_OK)
    except Exception as e:
        print('Error:🚨🚨🚨🚨', e)
        return Response({'error': str(e)}, status= status.HTTP_400_BAD_REQUEST)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def update_user_profile_view(req):
    try:
        user = req.user
        serializer = UserProfileSerializer(user, data = req.data, partial= True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status= status.HTTP_200_OK)
        return Response(serializer.error_messages, status= status.HTTP_400_BAD_REQUEST)
    except Exception as e:
        print('Error:🚨🚨🚨🚨', e)
        return Response({'error': str(e)}, status= status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_user_profile_view(req):
    try:
        user = req.user
        user.delete()
        return Response({'message': 'User deleted successfully'}, status= status.HTTP_200_OK)
    except Exception as e:
        print('Error:🚨🚨🚨🚨', e)
        return Response({'error': str(e)}, status= status.HTTP_400_BAD_REQUEST)