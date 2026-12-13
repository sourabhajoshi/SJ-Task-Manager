from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RegisterView, LoginAPIView, LogoutAPIView, UserManagementViewSet

router = DefaultRouter()
router.register(r'', UserManagementViewSet, basename='user')

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginAPIView.as_view(), name='login'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),   
    path('', include(router.urls)),  # Include the router URLs
]