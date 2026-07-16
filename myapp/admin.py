from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(Login)
class LoginAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'password', 'phone', "role", "status","id_proof")
    search_fields = ('name', 'email')

@admin.register(Contact_detail)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'message', 'timestamp')

@admin.register(UserProfile)
class UserAdmin(admin.ModelAdmin):
    list_display = ('user', 'date_of_birth', 'address', "state","city", 'user_image')

@admin.register(State)
class StateAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['state','name']

@admin.register(Farmerprofile)
class FarmerAdmin(admin.ModelAdmin):
    list_display = ('user', 'address','state', 'city', 'bank_name', "bank_no","ifsc_code",'farmer_image')

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['cateName','description']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('farmer','name', 'Cate', 'base_price','price', 'quantity', 'timestamp', 'image1')

@admin.register(Offer)
class OfferAdmin(admin.ModelAdmin):
    list_display = ('product','discount', 'offer_date', 'offer_expiry_date', 'status')

@admin.register(productCart)
class ProductCartAdmin(admin.ModelAdmin):
    list_display = ('user', 'product', 'Price', 'Quantity', 'total', 'Order_status', 'timeStamp')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'razorpay_order_id', 'razorpay_payment_id', 'razorpay_signature','payment_mode','status','offline_reference','offline_remarks','address')

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('user','order','ratings','comment','timestamp')

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ('user','order','subject','description','timestamp')