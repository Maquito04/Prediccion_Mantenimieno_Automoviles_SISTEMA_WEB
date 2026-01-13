from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenRefreshView
from django.urls import path, include

from .views import (
    register_view,
    login_view,
    me_view,
    logout_view,
    PermissionViewSet,
    RoleViewSet,
    UserViewSet,
)

# Router para ViewSets
router = DefaultRouter()
router.register(r'permissions', PermissionViewSet, basename='permission')
router.register(r'roles', RoleViewSet, basename='role')
router.register(r'users', UserViewSet, basename='user')

urlpatterns = [
    # Autenticación
    path('auth/register/', register_view, name='auth-register'),
    path('auth/login/', login_view, name='auth-login'),
    path('auth/logout/', logout_view, name='auth-logout'),
    path('auth/me/', me_view, name='auth-me'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),

    # CRUD de roles, permisos y usuarios
    path('', include(router.urls)),
]