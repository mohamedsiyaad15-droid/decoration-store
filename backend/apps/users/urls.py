from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    CustomTokenObtainPairView, UserListCreateView, UserDetailView,
    CurrentUserView, ChangePasswordView, enable_2fa, verify_2fa, disable_2fa,
    ActivityLogListView, LoginHistoryListView
)

urlpatterns = [
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('users/', UserListCreateView.as_view(), name='user_list_create'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user_detail'),
    path('me/', CurrentUserView.as_view(), name='current_user'),
    path('me/change-password/', ChangePasswordView.as_view(), name='change_password'),
    path('me/enable-2fa/', enable_2fa, name='enable_2fa'),
    path('me/verify-2fa/', verify_2fa, name='verify_2fa'),
    path('me/disable-2fa/', disable_2fa, name='disable_2fa'),
    path('activity-logs/', ActivityLogListView.as_view(), name='activity_logs'),
    path('login-history/', LoginHistoryListView.as_view(), name='login_history'),
]
