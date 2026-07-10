from rest_framework import serializers
from .models import Category, Product, ProductMedia

class CategorySerializer(serializers.ModelSerializer):
    product_count = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'description', 'product_count', 'created_at']
        read_only_fields = ['id', 'created_at']

class ProductMediaSerializer(serializers.ModelSerializer):
    url = serializers.SerializerMethodField()
    
    class Meta:
        model = ProductMedia
        fields = ['id', 'product', 'file', 'media_type', 'caption', 'is_primary', 'url', 'created_at']
        read_only_fields = ['id', 'created_at']
    
    def get_url(self, obj):
        return obj.url

class ProductListSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    primary_image = serializers.SerializerMethodField()
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'category', 'category_name', 'price', 'quantity', 
                 'location', 'min_quantity', 'primary_image', 'created_at']
    
    def get_primary_image(self, obj):
        primary_media = obj.media.filter(is_primary=True).first()
        if primary_media:
            return primary_media.url
        return None

class ProductDetailSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    media = ProductMediaSerializer(many=True, read_only=True)
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    updated_by_username = serializers.CharField(source='updated_by.username', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'name', 'sku', 'description', 'category', 'category_name', 
                 'price', 'quantity', 'min_quantity', 'max_quantity', 'location',
                 'media', 'created_at', 'updated_at', 'created_by_username', 'updated_by_username']
        read_only_fields = ['id', 'created_at', 'updated_at']

class ProductCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['name', 'sku', 'description', 'category', 'price', 'quantity', 
                 'min_quantity', 'max_quantity', 'location']
    
    def validate_sku(self, value):
        if Product.objects.filter(sku=value).exists():
            raise serializers.ValidationError("Product with this SKU already exists.")
        return value

class QuantityUpdateSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=0)
    reason = serializers.CharField(max_length=200, required=False, allow_blank=True)