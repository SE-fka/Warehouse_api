from rest_framework import serializers
from .models import AuditLog

class AuditLogSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_sku = serializers.CharField(source='product.sku', read_only=True)
    
    class Meta:
        model = AuditLog
        fields = ['id', 'user', 'username', 'product', 'product_name', 'product_sku',
                 'action', 'old_value', 'new_value', 'reason', 'ip_address', 'created_at']
        read_only_fields = ['id', 'created_at']