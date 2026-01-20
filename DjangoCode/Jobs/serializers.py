from rest_framework import serializers
from .models import Job, Application
from user.serializers import UserProfileSerializer

class JobSerializer(serializers.ModelSerializer):
    posted_by = UserProfileSerializer(read_only=True)
    application_counts = serializers.SerializerMethodField()
    
    class Meta:
        model = Job
        fields = ['id', 'title', 'description', 'company', 'location', 'status', 'experience_level', 'requirements', 'posted_by', 'created_at', 'updated_at', 'salary', 'application_counts']

    def get_application_counts(self, obj):
        return obj.applications.count()

class JobOpeningSerializer(serializers.ModelSerializer):
    application_counts = serializers.SerializerMethodField()
    class Meta:
        model = Job
        fields = ['id', 'title', 'description','company', 'location','status', 'experience_level', 'requirements', 'salary', 'application_counts']
    def get_application_counts(self, obj):
        return obj.applications.count()

class ApplicationSerializer(serializers.ModelSerializer):
    applicant = UserProfileSerializer(read_only=True)
    job_detail = JobSerializer(source='job', read_only=True)
    
    class Meta:
        model = Application
        fields = ['id', 'job', 'job_detail', 'applicant', 'cover_letter', 'status', 'applied_at', 'updated_at']
        read_only_fields = ['id', 'applicant', 'status', 'applied_at', 'updated_at', 'job_detail']
    
    def validate(self, attrs):
        user = self.context['request'].user
        job = attrs.get('job')
        if Application.objects.filter(applicant=user, job=job).exists():
            raise serializers.ValidationError("You have already applied for this job.")
        return attrs
    
    def create(self, validated_data):
        user = self.context['request'].user
        application = Application.objects.create(
            applicant=user,
            job=validated_data['job'],
            cover_letter=validated_data['cover_letter']
        )
        return application

class ApplicationStatusUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ['status']