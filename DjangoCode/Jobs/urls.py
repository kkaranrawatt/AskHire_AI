from django.urls import path
from .views import JobListCreateView, Jobdetailview, Jobapplicationlistcreateview, MyApplicationView, JobApplicationDetailView
from . import views as vs
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
urlpatterns = [
    path('', JobListCreateView.as_view(), name='job-list-create'),
    path('<int:pk>/', Jobdetailview.as_view(), name='job-detail'),
    path('application/', Jobapplicationlistcreateview.as_view(), name='job-application-list'),
    path('myapplication/', MyApplicationView.as_view(), name='my-application'),
    path('applications/<int:pk>/', JobApplicationDetailView.as_view(), name='application-detail'),
]
