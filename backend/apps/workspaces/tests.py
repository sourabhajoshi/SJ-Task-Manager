from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.db.models.deletion import ProtectedError
from rest_framework import status
from rest_framework.test import APITestCase
from .models import Workspace


# get our custom user model
User = get_user_model()

class WorkspaceModelTestCase(TestCase):
    
    def setUp(self):
        # create a test user
        self.user = User.objects.create_user(
            username='testuser',
            email="testuser@example.com",
            password='testpassword'
        )
        
        # get workspace list api url
        self.workspace_url = reverse('workspace-list')
        
        # create a test workspace
        self.workspace = Workspace.objects.create(
            name='Test Workspace',
            description='This is a test workspace.',
            owner=self.user
        )
        
        

