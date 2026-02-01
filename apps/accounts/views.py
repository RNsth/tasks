from rest_framework.generics import CreateAPIView
from .serializers import UserSerializer,LoginSerializer
from rest_framework_simplejwt.views import TokenObtainPairView

class RegisterView(CreateAPIView):
    serializer_class = UserSerializer
class LoginView(TokenObtainPairView):
    serializer_class = LoginSerializer