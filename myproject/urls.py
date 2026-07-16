"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('contact', views.contact, name='contact'),
    path('about', views.about, name='about'),
    path('signup', views.signup, name='signup'),
    path('login', views.login, name='login'),
    path('logout', views.logout, name='logout'),
    path('adduser', views.adduser, name='adduser'),
    path('showuser', views.showuser, name='showuser'),
    path('editprofile', views.editprofile, name='editprofile'),
    path('update', views.update, name='update'),
    path('addfarmer', views.addfarmer, name='addfarmer'),
    path('showfarmer', views.showfarmer, name='showfarmer'),
    path('editfarmerprofile', views.editfarmerprofile, name='editfarmerprofile'),
    path('updatefarmer', views.updatefarmer, name='updatefarmer'),
    path('product_form', views.product_form, name='product_form'),
    path('shop', views.shop, name='shop'),
    path('shopdetail', views.shopdetail, name='shopdetail'),
    path('ecommerce-single/<int:product_id>', views.shopdetail, name='ecommerce-single'),
    path('add_to_cart', views.add_to_cart, name='add_to_cart'),
    path('ecommerce-cart', views.ecommerce_cart, name='ecommerce-cart'),
    path('increaseitem/<int:id>', views.increaseitem, name="increseitem"),
    path('decreaseitem/<int:id>', views.decreaseitem, name="decreseitem"),
    path('update_product_quantity/', views.update_product_quantity, name='update_product_quantity'),
    path('removefromcart/<int:id>', views.removefromcart, name='removefromcart'),
    path('payment-status/', views.success, name='payment_status'),
    path('complaint_submit', views.complaint_submit, name='complaint_submit'),
    path('storefeedback', views.storefeedback, name='storefeedback'),
    path('payment', views.payment, name='payment'),
    path('vieworder/<int:id>', views.vieworder, name='vieworder'),
    path('farmerproduct', views.farmerproduct, name='farmerproduct'),
    path('deleteProduct/<int:eid>', views.deleteProduct, name='deleteservice'),
    path('showorder', views.showorder, name='showorder'),
    path('find_products', views.find_products, name='find_products'),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
