from rest_framework import serializers
from .models import Branch, Process


class BranchSerializer(serializers.ModelSerializer):
    class Meta:
        model = Branch
        fields = ['id', 'name', 'address']


class ProcessSerializer(serializers.ModelSerializer):
    branch_name = serializers.CharField(source='branch.name', read_only=True)

    class Meta:
        model = Process
        fields = ['id', 'name', 'branch', 'branch_name']