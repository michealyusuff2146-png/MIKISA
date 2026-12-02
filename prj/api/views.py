from rest_framework import generics, permissions, views
from rest_framework.response import Response
from api.serializers import TestEndpointSerializer, ProductSerializer
# Create your views here.
class TestEndpointView(generics.GenericAPIView):
    serializer_class = TestEndpointSerializer
    def get(self, request):
        return Response(data={"message": "OK"}, status=200)
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(data={"message":"This is a post request response"}, status=201)

class ProductView(generics.GenericAPIView):
    serializer_class = ProductSerializer
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        pass
    def post(self, request):
        user = request.user
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(seller=user)
        return Response(data=serializer.data, status=201)
