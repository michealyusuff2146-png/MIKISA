from rest_framework import serializers
from api.models import Product

class TestEndpointSerializer(serializers.Serializer):
    name = serializers.CharField()
    address = serializers.CharField()


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id","name", "quantity", "price", "description"]