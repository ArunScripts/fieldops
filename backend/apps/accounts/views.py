from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from .serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from .permissions import IsManagerOrDispatcher



class MeView(RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

class DispatcherOnlyPingView(APIView):
    permission_classes = [IsManagerOrDispatcher]

    def get(self, request):
        return Response({'message': f'Hello {request.user.username}, you are a {request.user.role}'})    