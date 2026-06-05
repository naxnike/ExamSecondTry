from rest_framework import generics
from .models import Branch, Process
from .serializers import BranchSerializer, ProcessSerializer


class BranchListView(generics.ListAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer


class BranchDetailView(generics.RetrieveAPIView):
    queryset = Branch.objects.all()
    serializer_class = BranchSerializer


class ProcessListView(generics.ListAPIView):
    serializer_class = ProcessSerializer

    def get_queryset(self):
        queryset = Process.objects.all()
        branch_id = self.request.query_params.get('branch_id')
        if branch_id:
            queryset = queryset.filter(branch_id=branch_id)
        return queryset


class ProcessDetailView(generics.RetrieveAPIView):
    queryset = Process.objects.all()
    serializer_class = ProcessSerializer