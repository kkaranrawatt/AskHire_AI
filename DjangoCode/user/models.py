from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager, PermissionsMixin
# Create your models here.

class UserManager(BaseUserManager):
    def create_user(self, email, username, password =None, **extra_fields):
        if not email:
            raise ValueError ("email not defined")
        
        email = self.normalize_email(email)
        user = self.model(email = email, username= username, **extra_fields)
        user.set_password(password)
        user.save(using = self._db)
        return user
    
    def create_superuser( self, email, username, password = None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError ('superuser must have is_staff = True')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError ('superuser must have is_superuser = True')
        
        return self.create_user(email, username, password, **extra_fields)

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        Recruiter = "RECRUITER", "Recruiter"
        Candidate = "CANDIDATE", "Candidate"
    role = models.CharField(max_length=20, choices= Role.choices, default= Role.Candidate)
    
    email = models.EmailField(unique=True)
    username = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100, null= True, blank= False)
    last_name = models.CharField(max_length=100, null=True, blank=False)
    phone_number= models.CharField(max_length=15, null=True, blank=False)
    experience_years= models.PositiveIntegerField(null=True, blank=False)
    skills= models.TextField(null=True, blank=False)

    created_at = models.DateTimeField(auto_created=True, auto_now_add=True)
    updated_at = models.DateTimeField(auto_created=True, auto_now=True)

    resume = models.FileField(upload_to='resumes/', null=True, blank=True)
    profile_picture = models.ImageField(upload_to='profile_pictures/', null=True, blank=True)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS =["username"]


    def __str__(self):
        return self.email
    
    @property
    def is_admin(self):
        return self.role == self.Role.ADMIN
    
    @property
    def is_recruiter(self):
        return self.role == self.Role.Recruiter
    
    @property
    def is_candidate(self):
        return self.role == self.Role.Candidate


