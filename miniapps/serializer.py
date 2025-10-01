from rest_framework import serializers
from .models import MiniAppTransaction, MiniApp

class OpenMiniAppSerializer(serializers.Serializer):
    miniapp_uuid = serializers.CharField()
    user_uuid = serializers.CharField()

from rest_framework import serializers

# Serializer cho các ảnh trong item
class ItemImageSerializer(serializers.Serializer):
    imageUrl = serializers.URLField()
    uuid = serializers.UUIDField()

# Serializer cho item trong orderInfo
class OrderItemSerializer(serializers.Serializer):
    productId = serializers.UUIDField()
    name = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    quantity = serializers.IntegerField()
    images = ItemImageSerializer(many=True)

# Serializer cho orderInfo
class OrderInfoSerializer(serializers.Serializer):
    orderId = serializers.UUIDField()
    transactionId = serializers.CharField()
    status = serializers.CharField()
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)
    currency = serializers.CharField()
    description = serializers.CharField()
    expiresAt = serializers.DateTimeField()
    createdAt = serializers.DateTimeField()
    items = OrderItemSerializer(many=True)

# Serializer cho customerInfo
class CustomerInfoSerializer(serializers.Serializer):
    externalUserId = serializers.UUIDField()

# Serializer cho merchantInfo
class MerchantInfoSerializer(serializers.Serializer):
    orderId = serializers.UUIDField()
    transactionId = serializers.CharField()

# Serializer cho payload
class PayloadSerializer(serializers.Serializer):
    status = serializers.CharField()
    accountNumber = serializers.CharField()
    bin = serializers.CharField()
    amount = serializers.DecimalField(max_digits=10, decimal_places=2)
    currency = serializers.CharField()
    description = serializers.CharField()
    merchantInfo = MerchantInfoSerializer()
    expiresAt = serializers.DateTimeField()
    customerInfo = CustomerInfoSerializer()
    orderInfo = OrderInfoSerializer()

# Serializer chính nhận từ FE
class CreatePaymentInputSerializer(serializers.Serializer):
    type = serializers.CharField()
    payload = PayloadSerializer()


class PaymentActionSerializer(serializers.Serializer):
    transaction_id = serializers.CharField()
    result = serializers.JSONField(required=False)
