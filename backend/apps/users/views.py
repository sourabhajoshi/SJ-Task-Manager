from rest_framework import filters
from rest_framework.views import APIView
from rest_framework import viewsets
from rest_framework.response import Response
from .serializers import RegisterSerializer, LoginSerializer, LogoutSerializer, UsermanagmentSerializer
from rest_framework import status
from rest_framework.permissions import AllowAny
from django.contrib.auth import get_user_model

User = get_user_model()

class UserManagementViewSet(viewsets.ModelViewSet):
    # not required persmission for now
    permission_classes = [AllowAny]
    
    # get all user detail from db
    queryset = User.objects.all()
    
    # user data validation and serialization
    serializer_class = UsermanagmentSerializer
    
    # filter and ordering configuration
    filter_backends = [ filters.SearchFilter, filters.OrderingFilter]
    
    # search using these fields
    search_fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'role']
    # order using these fields
    ordering_fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'role', 'created_at']
    
    ordering = ['-created_at']  # default ordering
    

class RegisterView(APIView):
    # Anyone can access this endpoint
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response(
                {
                    "message": "User registered successfully.",
                    "user":{
                        "id": user.id,
                        "username": user.username,
                        "email": user.email,
                        "phone": user.phone,
                        "role": user.role,
                    }
                },
            status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LogoutAPIView(APIView):
    def post(self, request):
        serializer = LogoutSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "User logged out successfully."}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
