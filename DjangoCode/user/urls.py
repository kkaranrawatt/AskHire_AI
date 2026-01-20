from django.urls import path
from .views import UserLoginView, UserRegisterView
from . import views as vs
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
urlpatterns = [
    path('register/', UserRegisterView.as_view(), name='register'),
    path('login/', UserLoginView.as_view(), name='login'),
    path('profile/', vs.user_profile_view, name='profile'),
    path('profile/update/', vs.update_user_profile_view, name='update-profile'),
    path('profile/delete/', vs.delete_user_profile_view, name='delete-profile'),
]
