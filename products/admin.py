from django.contrib import admin
from .models import Product,Offer


# So basically we added this to control what gets displayed on our products page in the administration page showing products
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock') # This tuple helps us determine what columns get displayed for a product, we got these column names from the properties of the original product class

#Same for Offer we want to display code and discount column so we make OfferAdmin class for that to inherit from model Admin then the respective tuple
class OfferAdmin(admin.ModelAdmin):
    list_display = ('code', 'discount')



# Register your models here.
admin.site.register(Product,ProductAdmin)
admin.site.register(Offer,OfferAdmin)



