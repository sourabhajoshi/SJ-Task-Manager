from rest_framework import serializers
from .models import Workspace, WorkspaceMembership 
from django.contrib.auth import get_user_model

User = get_user_model()

class WorkspaceSerializer(serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), required=False)

    class Meta:
        model = Workspace
        fields = ['id', 'name', 'description', 'owner', 'created_at', 'updated_at']

        # these fields are read-only and cannot be modified by the user
        read_only_fields = ['id', 'created_at', 'updated_at']

        def validate_name(self, value):
            value = value.strip()

            if value == "":
                raise serializers.ValidationError("Workspace name cannot be empty.")
            return value 
        
        
class WorkspaceMembershipSerializer(serializers.ModelSerializer):
    user = serializers.PrimaryKeyRelatedField(queryset=User.objects.all(), required=False)
    workspace = serializers.PrimaryKeyRelatedField(queryset=Workspace.objects.all(), required=False)
    
    class Meta:
        model = WorkspaceMembership
        fields = ['id', 'workspace', 'user', 'role', 'created_at', 'joined_at']
        read_only_fields = ['id', 'created_at', 'joined_at']
        
        def validate_name(self, value):
            value = value.strip()

            if not value:
                raise serializers.ValidationError(
                    "Workspace name cannot be empty."
                )

            return value

        def validate(self, data):

            name = data.get(
                'name',
                self.instance.name if self.instance else None
            )

            owner = data.get(
                'owner',
                self.instance.owner if self.instance else self.context['request'].user
            )

            # Check if workspace already exists for this owner
            existing_workspace = Workspace.objects.filter(
                name__iexact=name,
                owner=owner
            )

            # Exclude current workspace during updates
            if self.instance:
                existing_workspace = existing_workspace.exclude(
                    pk=self.instance.pk
                )

            if existing_workspace.exists():
                raise serializers.ValidationError({
                    "name": "A workspace with this name already exists."
                })

            return data