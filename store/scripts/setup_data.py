
from store.models import Product, Order, OrderItem
def run():
    if Product.objects.count()==0:
        Product.objects.create(name='Mixed Fruit Box (5 types)', description='Apple, Banana, Papaya, Pineapple, Watermelon', price=129.00)
        Product.objects.create(name='Tropical Box (6 types)', description='Mango, Papaya, Pineapple, Kiwi, Banana, Orange', price=179.00)
        Product.objects.create(name='Protein Box (5 types)', description='Apple, Pear, Banana, Pomegranate, Grapes', price=149.00)
        print('Sample products created.')
    else:
        print('Products already exist.')
