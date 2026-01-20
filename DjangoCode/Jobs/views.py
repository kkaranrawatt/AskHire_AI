from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status, generics, permissions
from .serializers import JobSerializer, JobOpeningSerializer, ApplicationSerializer, ApplicationStatusUpdateSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Job, Application
from django.db.models import Q


# Create your views here.
class IsrecruiterOrReadonly(permissions.BasePermission):
    def haspermission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and request.user.is_recruiter

class JobListCreateView(generics.ListCreateAPIView):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsrecruiterOrReadonly]

    def get_queryset(self):
        query_set = Job.objects.all()
        status_param = self.request.query_params.get('status')
        if status_param:
            query_set = query_set.filter(status=status_param)
        else:
            if not getattr(self.request.user, 'is_authenticated', False) or getattr(self.request.user, 'is_candidate', False):
                query_set = query_set.filter(status=Job.Status.OPEN)

        exp_level = self.request.query_params.get('experience_level')
        if exp_level:
            query_set = query_set.filter(experience_level=exp_level)

        search = self.request.query_params.get('search')
        if search:
            query_set = query_set.filter(Q(company__icontains=search) | Q(title__icontains=search))
        return query_set
    
    def perform_create(self, serializers):
        serializers.save(posted_by = self.request.user)
    
class Jobdetailview(generics.RetrieveUpdateDestroyAPIView):
    query_set=Job.objects.all()
    serializer_class = JobSerializer
    permission_classes = [IsrecruiterOrReadonly]

    def get_queryset(self):
        query_set=Job.objects.all()
        if not self.request.user.is_authenticated or self.request.user.is_candidate:
                query_set=query_set.filter(status=Job.Status.OPEN)
        return query_set

class Jobapplicationlistcreateview(generics.ListCreateAPIView):
    serializer_class= ApplicationSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        user=self.request.user
        if user.is_recruiter:
            job_id=self.request.query_params.get('job_id')
            if job_id:
                return Application.objects.filter(job_id=job_id)
            return Application.objects.filter(job__posted_by=user)
        else:
            return Application.objects.filter(applicant=user)
    
class JobApplicationDetailView(generics.RetrieveUpdateAPIView):
    serializer_class= ApplicationStatusUpdateSerializer
    query_set=Application.objects.all()
    permission_classes=[IsAuthenticated]

    def get_serializers_classes(self):
        if self.request.method in ['PUT','PATCH']:
            return ApplicationStatusUpdateSerializer
        return ApplicationSerializer
    
    def get_queryset(self):
        user=self.request.user
        if user.is_recruiter:
            return Application.objects.filter(job__posted_by=user)
        return Application.objects.filter(applicant=user)
    

class MyApplicationView(generics.ListAPIView):
    serializer_class= ApplicationSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Application.objects.filter(applicant=self.request.user)
    
    
    

    