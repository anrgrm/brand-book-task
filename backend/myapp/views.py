from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product, Cart
from .serializers import ProductSerializer, CartSerializer


@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    return Response(ProductSerializer(products, many=True).data)


@api_view(['GET'])
def cart_list(request):
    cart = Cart.objects.select_related('product').all()
    return Response(CartSerializer(cart, many=True).data)


@api_view(['POST'])
def cart_add(request):
    product_id = request.data.get('product_id')
    try:
        product = Product.objects.get(pk=product_id)
    except Product.DoesNotExist:
        return Response({'error': 'Product not found'}, status=status.HTTP_404_NOT_FOUND)

    item, created = Cart.objects.get_or_create(product=product)
    if not created:
        item.quantity += 1
        item.save()
    return Response(CartSerializer(item).data, status=status.HTTP_201_CREATED)


@api_view(['PATCH'])
def cart_update(request, pk):
    try:
        item = Cart.objects.get(pk=pk)
    except Cart.DoesNotExist:
        return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)

    quantity = request.data.get('quantity')
    if quantity is not None and int(quantity) > 0:
        item.quantity = int(quantity)
        item.save()
        return Response(CartSerializer(item).data)
    return Response({'error': 'Invalid quantity'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def cart_remove(request, pk):
    try:
        Cart.objects.get(pk=pk).delete()
    except Cart.DoesNotExist:
        return Response({'error': 'Cart item not found'}, status=status.HTTP_404_NOT_FOUND)
    return Response(status=status.HTTP_204_NO_CONTENT)
