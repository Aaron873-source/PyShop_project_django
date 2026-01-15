from django.http import HttpResponse
from django.shortcuts import render
from .models import Product



# Create your views here.


# So now on our index home page we want to display the list of products from the database and display them in a html template
def index(request):
    products = Product.objects.all()# This returns all products we have in our database
    return render(request,'index.html', {'products': products}) # Now in order to return a template we use the "render" method imported above and pass the request and the template file name as a string to handle
    #Above we also added a dictionary containing the products to be passed to the template

def new_products(request):
    return HttpResponse('New Product Page')
