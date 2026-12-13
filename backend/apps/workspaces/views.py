from django.db import IntegrityError, transaction
from django.shortcuts import render
from jsonschema import ValidationError
from rest_framework import viewsets
from rest_framework.permissions import AllowAny

from .models import Workspace, WorkspaceMembership
from .serializers import WorkspaceSerializer, WorkspaceMembershipSerializer

class WorkspaceViewSet(viewsets.ModelViewSet):
    # getch all workspace details from db and for owner use select_related to fetch user details in single query
    queryset = Workspace.objects.select_related('owner').all()
    serializer_class = WorkspaceSerializer
    permission_classes = [AllowAny]  # Adjust permissions as needed

    def perform_create(self, serializer):
        # Automatically set the owner to the currently authenticated user
        serializer.save() 
        
class WorkspaceMembershipViewSet(viewsets.ModelViewSet):
    queryset = WorkspaceMembership.objects.select_related('workspace', 'user').all()
    serializer_class = WorkspaceMembershipSerializer
    permission_classes = [AllowAny]  # Adjust permissions as needed

    def perform_create(self, serializer):
        try:
            with transaction.atomic():
                serializer.save()
        except IntegrityError:
            raise ValidationError("This user is already a member of this workspace.")
