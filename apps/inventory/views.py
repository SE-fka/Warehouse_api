from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from django.db.models import Q, Count
from django.shortcuts import get_object_or_404
from .models import Category, Product, ProductMedia
from .serializers import (
    CategorySerializer, ProductListSerializer, ProductDetailSerializer,
    ProductCreateSerializer, ProductMediaSerializer, QuantityUpdateSerializer
)
from .permissions import IsAdminOrReadOnly
from apps.audit.models import AuditLog

class CategoryViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing product categories.
    
    Admin users can create, update, and delete categories.
    All authenticated users can view categories.
    """
    queryset = Category.objects.all().annotate(
        product_count=Count('products')
    )
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    search_fields = ['name', 'description']

class ProductViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing products.
    
    Features:
    - Full CRUD operations
    - Search by name, SKU, description
    - Filter by category and quantity
    - Media upload (images/videos)
    - Quantity tracking with audit logs
    """
    queryset = Product.objects.all()
    permission_classes = [IsAdminOrReadOnly]
    parser_classes = [MultiPartParser, FormParser]
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProductListSerializer
        if self.action == 'create':
            return ProductCreateSerializer
        if self.action in ['retrieve', 'update', 'partial_update']:
            return ProductDetailSerializer
        return ProductDetailSerializer
    
    def get_queryset(self):
        # Check if this is a Swagger schema generation request
        if getattr(self, 'swagger_fake_view', False):
            return Product.objects.none()
        
        queryset = Product.objects.all()
        
        # Search
        search = self.request.query_params.get('search', '')
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search) |
                Q(sku__icontains=search) |
                Q(description__icontains=search)
            )
        
        # Filter by category
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category_id=category)
        
        # Filter by min/max quantity
        min_qty = self.request.query_params.get('min_quantity')
        max_qty = self.request.query_params.get('max_quantity')
        if min_qty:
            queryset = queryset.filter(quantity__gte=min_qty)
        if max_qty:
            queryset = queryset.filter(quantity__lte=max_qty)
        
        return queryset.select_related('category').prefetch_related('media')
    
    def perform_create(self, serializer):
        if not getattr(self, 'swagger_fake_view', False):
            serializer.save(
                created_by=self.request.user,
                updated_by=self.request.user
            )
    
    def perform_update(self, serializer):
        if not getattr(self, 'swagger_fake_view', False):
            serializer.save(updated_by=self.request.user)
    
    @action(detail=True, methods=['post'])
    def update_quantity(self, request, pk=None):
        """
        Update product quantity and create audit log.
        
        This endpoint:
        1. Updates the product quantity
        2. Creates an audit log entry
        3. Tracks who made the change
        4. Records old and new values
        """
        product = self.get_object()
        old_quantity = product.quantity
        
        serializer = QuantityUpdateSerializer(data=request.data)
        if serializer.is_valid():
            new_quantity = serializer.validated_data['quantity']
            reason = serializer.validated_data.get('reason', '')
            
            product.quantity = new_quantity
            product.updated_by = request.user
            product.save()
            
            # Create audit log
            AuditLog.objects.create(
                user=request.user,
                product=product,
                action='QUANTITY_UPDATE',
                old_value=str(old_quantity),
                new_value=str(new_quantity),
                reason=reason,
                ip_address=self.get_client_ip(request)
            )
            
            return Response({
                'message': 'Quantity updated successfully',
                'old_quantity': old_quantity,
                'new_quantity': new_quantity
            })
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['post'], parser_classes=[MultiPartParser, FormParser])
    def upload_media(self, request, pk=None):
        """
        Upload media (image/video) for a product.
        """
        product = self.get_object()
        
        file = request.FILES.get('file')
        if not file:
            return Response({'error': 'No file provided'}, status=status.HTTP_400_BAD_REQUEST)
        
        media_type = request.data.get('media_type', 'image')
        caption = request.data.get('caption', '')
        is_primary = request.data.get('is_primary', 'false').lower() == 'true'
        
        media = ProductMedia.objects.create(
            product=product,
            file=file,
            media_type=media_type,
            caption=caption,
            is_primary=is_primary,
            uploaded_by=request.user
        )
        
        # If this is primary, unset other primary media
        if is_primary:
            ProductMedia.objects.filter(product=product).exclude(id=media.id).update(is_primary=False)
        
        serializer = ProductMediaSerializer(media)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['delete'])
    def delete_media(self, request, pk=None):
        """
        Delete media from a product.
        """
        product = self.get_object()
        media_id = request.data.get('media_id')
        
        if not media_id:
            return Response({'error': 'media_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        media = get_object_or_404(ProductMedia, id=media_id, product=product)
        media.delete()
        return Response({'message': 'Media deleted successfully'})
    
    def get_client_ip(self, request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip