from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet

router = DefaultRouter()
router.register(r'users', UserViewSet)  # Registra el ViewSet

urlpatterns = [
    path('api/', include(router.urls)),  # Incluye las rutas del API
]
