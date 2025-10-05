
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from .models import Product, Order, OrderItem
import json
from django.views.decorators.csrf import csrf_exempt

def index(request):
    return render(request, 'store/index.html')

def customers_view(request):
    orders = Order.objects.all().order_by('-created_at')
    return render(request, 'store/customers.html', {'orders': orders})

def api_products(request):
    products = Product.objects.filter()
    data = [{'id': p.id, 'name': p.name, 'description': p.description, 'price': float(p.price)} for p in products]
    return JsonResponse(data, safe=False)

@csrf_exempt
def api_orders(request):
    if request.method != 'POST':
        return HttpResponseBadRequest('Only POST allowed')
    try:
        payload = json.loads(request.body)
        name = payload.get('customer_name','').strip()
        phone = payload.get('customer_phone','').strip()
        address = payload.get('address','').strip()
        items = payload.get('items', [])
        if not name or not items:
            return HttpResponseBadRequest('Missing name or items')
        order = Order.objects.create(customer_name=name, customer_phone=phone, address=address)
        for it in items:
            product_id = it.get('product')
            qty = int(it.get('qty',1))
            prod = get_object_or_404(Product, id=product_id)
            OrderItem.objects.create(order=order, product=prod, qty=qty)
        return JsonResponse({'status':'ok','order_id': order.id})
    except Exception as e:
        return HttpResponseBadRequest(str(e))
