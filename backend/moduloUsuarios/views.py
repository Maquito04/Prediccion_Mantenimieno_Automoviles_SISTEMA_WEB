from rest_framework import status, viewsets
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from rest_framework_simplejwt.exceptions import TokenError, InvalidToken

from .models import User, Role, Permission
from .serializers import (
    UserSerializer,
    RegisterSerializer,
    LoginSerializer,
    RoleSerializer,
    PermissionSerializer,
    ChangePasswordSerializer
)


# ==================== AUTENTICACIÓN ====================

@api_view(['POST'])
@permission_classes([AllowAny])
def register_view(request):
    """Registro de nuevo usuario"""
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()

        # Generar tokens JWT
        refresh = RefreshToken.for_user(user)

        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        }, status=status.HTTP_201_CREATED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """Login de usuario"""
    serializer = LoginSerializer(data=request.data, context={'request': request})

    if serializer.is_valid():
        user = serializer.validated_data['user']

        # Generar tokens JWT
        refresh = RefreshToken.for_user(user)

        # Actualizar last_login
        from django.utils import timezone
        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])

        return Response({
            'user': UserSerializer(user).data,
            'tokens': {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        })

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me_view(request):
    """Obtener información del usuario autenticado"""
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """Logout - Invalidar refresh token"""
    try:
        refresh_token = request.data.get("refresh_token")
        if not refresh_token:
            return Response(
                {"detail": "Se requiere el refresh token."},
                status=status.HTTP_400_BAD_REQUEST
            )

        token = RefreshToken(refresh_token)
        token.blacklist()

        return Response(
            {"detail": "Logout exitoso."},
            status=status.HTTP_205_RESET_CONTENT
        )
    except TokenError:
        return Response(
            {"detail": "Token inválido o expirado."},
            status=status.HTTP_400_BAD_REQUEST
        )
    except Exception as e:
        return Response(
            {"detail": str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )


# La vista refresh ya viene con simplejwt, solo necesitas agregarla en urls
# from rest_framework_simplejwt.views import TokenRefreshView


# ==================== CRUD PERMISOS ====================

class PermissionViewSet(viewsets.ModelViewSet):
    """ViewSet para CRUD de permisos"""
    queryset = Permission.objects.all()
    serializer_class = PermissionSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_permissions(self):
        """GET puede ser accedido por usuarios autenticados, resto solo admin"""
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]
        return [IsAuthenticated(), IsAdminUser()]


# ==================== CRUD ROLES ====================

class RoleViewSet(viewsets.ModelViewSet):
    """ViewSet para CRUD de roles"""
    queryset = Role.objects.all().prefetch_related('permissions')
    serializer_class = RoleSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_permissions(self):
        """GET puede ser accedido por usuarios autenticados, resto solo admin"""
        if self.action in ['list', 'retrieve']:
            return [IsAuthenticated()]
        return [IsAuthenticated(), IsAdminUser()]

    @action(detail=True, methods=['post'])
    def add_permission(self, request, pk=None):
        """Agregar un permiso a un rol"""
        role = self.get_object()
        permission_id = request.data.get('permission_id')

        try:
            permission = Permission.objects.get(id=permission_id)
            role.permissions.add(permission)
            return Response(
                RoleSerializer(role).data,
                status=status.HTTP_200_OK
            )
        except Permission.DoesNotExist:
            return Response(
                {"detail": "Permiso no encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )

    @action(detail=True, methods=['post'])
    def remove_permission(self, request, pk=None):
        """Remover un permiso de un rol"""
        role = self.get_object()
        permission_id = request.data.get('permission_id')

        try:
            permission = Permission.objects.get(id=permission_id)
            role.permissions.remove(permission)
            return Response(
                RoleSerializer(role).data,
                status=status.HTTP_200_OK
            )
        except Permission.DoesNotExist:
            return Response(
                {"detail": "Permiso no encontrado."},
                status=status.HTTP_404_NOT_FOUND
            )


# ==================== CRUD USUARIOS ====================

class UserViewSet(viewsets.ModelViewSet):
    """ViewSet para CRUD de usuarios"""
    queryset = User.objects.all().select_related('role')
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated, IsAdminUser]

    def get_permissions(self):
        """El usuario puede ver su propio perfil"""
        if self.action == 'me':
            return [IsAuthenticated()]
        return [IsAuthenticated(), IsAdminUser()]

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Obtener perfil del usuario actual"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def change_password(self, request, pk=None):
        """Cambiar contraseña de usuario"""
        user = self.get_object()

        # Solo el mismo usuario o admin puede cambiar la contraseña
        if request.user != user and not request.user.is_staff:
            return Response(
                {"detail": "No tienes permiso para realizar esta acción."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = ChangePasswordSerializer(data=request.data)
        if serializer.is_valid():
            # Verificar contraseña anterior
            if not user.check_password(serializer.validated_data['old_password']):
                return Response(
                    {"old_password": "Contraseña incorrecta."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Establecer nueva contraseña
            user.set_password(serializer.validated_data['new_password'])
            user.save()

            return Response(
                {"detail": "Contraseña actualizada exitosamente."},
                status=status.HTTP_200_OK
            )

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)