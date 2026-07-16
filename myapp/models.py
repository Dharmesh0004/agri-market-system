from django.db import models
from django.utils.safestring import mark_safe
from django.utils import timezone

# Create your models here.

class Login(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100, default="admin@123")
    phone = models.CharField(max_length=20, null=True, blank=True)

    ROLE = (
        ('User', 'User'),
        ('Farmer', 'Farmer'),
    )
    role = models.CharField(max_length=10, choices=ROLE)

    STATUS = (
        ("0", "unapproved"),
        ("1", "approved")
    )
    status = models.CharField(max_length=10, choices=STATUS, default='0')

    id_proof = models.FileField(upload_to='id_proofs/', null=True, blank=True, default=None)

    def pic(self):
        return mark_safe('<img src = "{}" width = "100">'.format(self.id_proof.url))
    pic.allow_tags = True

    def __str__(self):
        return self.name

class Contact_detail(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=30)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class State(models.Model):
    name = models.CharField(max_length=25)

    def __str__(self):
        return self.name

class City(models.Model):
    name = models.CharField(max_length=25)
    state = models.ForeignKey(State, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class UserProfile(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    date_of_birth = models.DateField(null=True, blank=True)
    address = models.TextField(null=True, blank=True)
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    userprofile_image = models.ImageField(upload_to='media/', blank=True, null=True)


    def user_image(self):
        return mark_safe('<img src = "{}" width = "100">'.format(self.userprofile_image.url))

    user_image.allow_tags = True

    def __str__(self):
        return self.user.name

class Farmerprofile(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    address = models.CharField(max_length=70)
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    bank_name = models.CharField(max_length=20)
    bank_no = models.BigIntegerField(unique=True)
    ifsc_code = models.CharField(max_length=15)
    farmer_picture = models.ImageField(upload_to='media/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.name}'s Profile"

    def farmer_image(self):
        return mark_safe('<img src = "{}" width = "100">'.format(self.farmer_picture.url))
    farmer_image.allow_tags = True

class ProductCategory(models.Model):
    cateName = models.CharField(max_length=25)
    description = models.TextField()

    def __str__(self):
        return self.cateName

class Product(models.Model):
    farmer = models.ForeignKey('Login', on_delete=models.CASCADE, limit_choices_to={'role': 'Farmer'}, default='')
    Cate = models.ForeignKey(ProductCategory, on_delete=models.CASCADE, default="")
    name = models.CharField(max_length=25)
    desc = models.TextField()
    base_price = models.IntegerField()
    price = models.IntegerField()
    quantity = models.PositiveIntegerField(default=0)
    timestamp = models.DateTimeField(auto_now=True)
    image1 = models.ImageField(upload_to='product_images/', blank=True, default='')

    def pic(self):
        return mark_safe('<img src = "{}" width = "100">'.format(self.image1.url))
    pic.allow_tags = True

    def __str__(self):
        return self.name

class Offer(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    discount = models.PositiveIntegerField()
    offer_date = models.DateField()
    offer_expiry_date = models.DateField()
    status = models.BooleanField(default=False)

class productCart(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    Price = models.IntegerField(default=100)
    Quantity = models.PositiveIntegerField(default=1)
    total = models.FloatField()
    Order_id = models.IntegerField(default=0)
    Order_status = models.IntegerField(default=0)
    timeStamp = models.DateTimeField(auto_now=True, editable=False)

    def __str__(self):
        return f"{self.user.name} - {self.product.name}"

    def save(self, *args, **kwargs):
        if not self.pk:
            product = self.product
            if product.quantity >= int(self.Quantity):  # Convert self.Quantity to an integer
                product.quantity -= int(self.Quantity)
                product.save()
                self.total = int(self.Quantity) * product.price  # Convert self.Quantity to an integer
            else:
                raise ValueError("Insufficient quantity available")
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        product = self.product
        product.quantity += self.Quantity
        product.save()
        super().delete(*args, **kwargs)

class Order(models.Model):
    PAYMENT_MODE_CHOICES = [
        ('online', 'Online Payment'),
        ('offline', 'Offline Payment'),
    ]

    PAYMENT_STATUS = (
        ("Pending", "Pending"),
        ("Paid", "Paid"),
        ("Failed", "Failed"),
    )

    user = models.ForeignKey(Login, on_delete=models.CASCADE)
    amount = models.FloatField()  # Store the total order amount
    razorpay_order_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_payment_id = models.CharField(max_length=255, blank=True, null=True)
    razorpay_signature = models.CharField(max_length=255, blank=True, null=True)
    payment_mode = models.CharField(max_length=10, choices=PAYMENT_MODE_CHOICES)  # Payment mode
    status = models.CharField(max_length=20, choices=PAYMENT_STATUS, default="Pending")
    offline_reference = models.CharField(max_length=255, blank=True, null=True)  # Reference number for offline payment
    offline_remarks = models.TextField(blank=True, null=True)  # Optional remarks for offline payments
    address = models.TextField(blank=True, null=True)  # Optional remarks for offline payments
    timestamp = models.DateTimeField(default=timezone.now)


    def get_total_amount(self):
        return self.amount

class Feedback(models.Model):
    user = models.ForeignKey('Login', on_delete=models.CASCADE, default="")
    order = models.ForeignKey('Order', on_delete=models.CASCADE, null=True, blank=True, default='')
    ratings = models.IntegerField()
    comment = models.CharField(max_length=300, default="")
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Feedback from {self.user.name}"

class Complaint(models.Model):
    user = models.ForeignKey('Login', on_delete=models.CASCADE, default="")
    order = models.ForeignKey('Order', on_delete=models.CASCADE, null=True, blank=True, default='')
    subject = models.CharField(max_length=255)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Complaint from {self.user.name} - {self.subject}"