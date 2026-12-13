from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import (SpectacularAPIView,SpectacularSwaggerView,)
from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView,)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/users/', include('apps.users.urls')),
    path('api/workspaces/', include('apps.workspaces.urls')),
]
