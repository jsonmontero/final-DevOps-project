from rest_framework import viewsets
from .models import User
from .serializers import UserSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()  # Consulta todos los usuarios
    serializer_class = UserSerializer  # Usa nuestro serializador
