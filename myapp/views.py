from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
# Create your views here.

def checksession(request):
    uid = request.session.get('log_id')

    if not uid:
        return None

    try:
        userdata = Login.objects.get(id=uid)
        is_farmer = userdata.role == "Farmer"

        if is_farmer:
            try:
                profile = Farmerprofile.objects.get(user=userdata)
            except Farmerprofile.DoesNotExist:
                profile = None
        else:
            try:
                profile = UserProfile.objects.get(user=userdata)
            except UserProfile.DoesNotExist:
                profile = None

        context = {
            'userdata': userdata,
            'is_farmer': is_farmer,
            'profile': profile,

        }
        return context
    except Login.DoesNotExist:
        return None

def index(request):
    context = checksession(request)
    if context is None:
        context = {}
    allproducts = Product.objects.all()
    categories = ProductCategory.objects.all()
    context['productdetails'] = allproducts
    context['alldepartments'] = categories
    return render(request,'index.html',context)

def about(request):
    context = checksession(request)
    return render(request,'about.html',context)

def contact(request):
    context = checksession(request)
    if request.method == "POST":
        Name = request.POST.get('name')
        Email = request.POST.get('email')
        Subject = request.POST.get('subject')
        Message = request.POST.get('message')

        if Contact_detail.objects.filter(email=Email).exists():
            messages.error(request, 'You have already filled out contact details.')
            return redirect('contact')  # Assuming you have a URL pattern named 'contact1'
        else:
            contactdata = Contact_detail(name=Name, email=Email, subject=Subject, message=Message)
            contactdata.save()
            messages.success(request, 'Your contact details have been saved.')
            return redirect('index')  # Ensure 'index' is the name of your URL pattern or view function

    return render(request,'contact.html',context)

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name1')
        email = request.POST.get('email1')
        password = request.POST.get('password1')
        phone = request.POST.get('phone1')
        role = request.POST.get('usertype')

        # Create a new Login object
        new_user = Login(name=name, email=email, password=password, phone=phone, role=role)

        # Check if id_proof1 exists in request.FILES
        if 'id_proof1' in request.FILES:
            id_proof = request.FILES['id_proof1']
            new_user.id_proof = id_proof

        # Save user based on their role
        if role == 'Farmer':
            messages.info(request, 'Registration done successfully. Please wait for your profile approval. It will take around 2-3 days.')
        else:
            messages.success(request, 'Data inserted successfully. You can login now.')

        new_user.save()

        # Redirect to a success page
        return redirect('index')

    return render(request, 'register.html')

def login(request):
    if request.method == "POST":
        Email1 = request.POST['email2']
        Password1 = request.POST['password2']
        try:
            user = Login.objects.get(email=Email1, password=Password1)

        except Login.DoesNotExist:
            user = None

        if user is not None:
            if user.role == "Farmer" and user.status == "0":
                print(user.role)
                print(user.status)
                messages.error(request, 'Your Profile is Under Approval Process. This may take upto 3 working days.')
            else:
                request.session['log_id'] = user.id
                request.session.save()
                messages.success(request, 'Login successful...')
                return redirect('/')
        else:
            messages.error(request, 'Invalid Email Id and Password. Please try again.')
            return redirect('/login')

    return render(request,'login.html')

def logout(request):
    try:
        del request.session['log_id']
        messages.success(request,'your logout successfully.')
    except:
        pass
    return render(request,'index.html')

def adduser(request):
    context = checksession(request)

    uid = request.session['log_id']
    states = State.objects.all()
    cities = City.objects.all()

    if request.method == 'POST':
        state = request.POST.get('state')
        city = request.POST.get('city')
        date_of_birth = request.POST.get('date_of_birth')
        address = request.POST.get('address')
        profile_image = request.FILES.get('profile_image')

        # Create or update Product instance
        state = State.objects.get(id=state)
        city = City.objects.get(id=city)

        product = UserProfile(user=Login(id=uid), state=state, city=city,address=address, date_of_birth=date_of_birth,
                          userprofile_image=profile_image)
        product.save()

        # Redirect or add additional logic as needed
        messages.success(request, 'Data added successfully')
        return redirect('index')

    context.update({'states': states, 'cities':cities})
    return render(request,'adduser.html', context)

def showuser(request):
    context = checksession(request)
    uid = request.session['log_id']
    alluserdetails = UserProfile.objects.get(user=Login(id=uid))
    context.update({
        'alldetail': alluserdetails,
    })
    return render(request,'showuser.html', context)

def editprofile(request):
    uid = request.session['log_id']
    fetchdata = UserProfile.objects.get(user=uid)

    cities = City.objects.all()
    states = State.objects.all()
    context = {
        'data': fetchdata,
        'states': states,
        'cities':cities,
    }
    print(context)
    return render(request, 'edituserdetail.html', context)

def update(request):
    context = checksession(request)
    if request.method == 'POST':
        uid = request.session['log_id']
        state = request.POST.get('state')
        city = request.POST.get('city')
        date_of_birth = request.POST.get('date_of_birth')
        address = request.POST.get('address')
        object = UserProfile.objects.get(user=uid)
        object.dob = date_of_birth
        object.address = address
        object.city = City(id=city)
        object.state = State(id=state)

        if 'profile_image' in request.FILES:
            file = request.FILES['profile_image']
            object.userprofile_image = file
        object.save()
        messages.success(request,'your profile has been completed..')

        return redirect('/showuser')
    else:
        return render(request, 'edituserdetail.html', context)

def addfarmer(request):
    context = checksession(request)

    uid = request.session['log_id']
    states = State.objects.all()
    cities = City.objects.all()

    if request.method == 'POST':
        state = request.POST.get('state')
        city = request.POST.get('city')
        address = request.POST.get('address')
        bank_name = request.POST.get('bank_name')
        bank_no = request.POST.get('bank_no')
        ifsc_code = request.POST.get('ifsc_code')
        farmer_image = request.FILES.get('farmer_image')

        # Create or update Product instance
        state = State.objects.get(id=state)
        city = City.objects.get(id=city)

        product = Farmerprofile(user=Login(id=uid), state=state, city=city,address=address,
                              bank_name=bank_name,bank_no=bank_no, ifsc_code=ifsc_code,farmer_picture=farmer_image)
        product.save()

        # Redirect or add additional logic as needed
        messages.success(request, 'Data added successfully')
        return redirect('index')

    context.update({'states': states, 'cities':cities})
    return render(request,'addfarmer.html', context)

def showfarmer(request):
    context = checksession(request)
    uid = request.session['log_id']
    allfarmerdetails = Farmerprofile.objects.get(user=Login(id=uid))
    context.update({
        'alldetail': allfarmerdetails,
    })
    return render(request,'showfarmer.html', context)

def editfarmerprofile(request):
    uid = request.session['log_id']
    fetchdata = Farmerprofile.objects.get(user=uid)

    cities = City.objects.all()
    states = State.objects.all()
    context = {
        'data': fetchdata,
        'states': states,
        'cities':cities,
    }
    print(context)
    return render(request, 'editfarmerdetail.html', context)

def updatefarmer(request):
    context = checksession(request)
    if request.method == 'POST':
        uid = request.session['log_id']
        state = request.POST.get('state')
        city = request.POST.get('city')
        address = request.POST.get('address')
        bank_name = request.POST.get('bank_name')
        bank_no = request.POST.get('bank_no')
        ifsc_code = request.POST.get('ifsc_code')
        object = Farmerprofile.objects.get(user=uid)
        object.address = address
        object.bank_name = bank_name
        object.bank_no = bank_no
        object.ifsc_code = ifsc_code
        object.city = City(id=city)
        object.state = State(id=state)

        if 'farmer_image' in request.FILES:
            file = request.FILES['farmer_image']
            object.farmer_picture = file
        object.save()
        messages.success(request,'your profile has been completed..')

        return redirect('/showfarmer')
    else:
        return render(request, 'editfarmerdetail.html', context)

def product_form(request):
    # Fetch sellers and product categories to populate dropdowns
    context = checksession(request)
    profile6 = context.get("profile")
    print(profile6)

    if profile6 == None:
        messages.error(request, "please complete your profile.")
        return redirect('profile')
    uid = request.session['log_id']
    categories = ProductCategory.objects.all()

    if request.method == 'POST':
        category_id = request.POST.get('category')
        name = request.POST.get('name')
        price = request.POST.get('price')
        description = request.POST.get('description')
        quantity = request.POST.get('quantity')
        product_image = request.FILES.get('product_image')

        # Create or update Product instance
        category = ProductCategory.objects.get(id=category_id)

        product = Product(farmer=Login(id=uid), Cate=category, name=name, desc=description, price=price,quantity=quantity,image1=product_image)
        product.save()

        # Redirect or add additional logic as needed
        messages.success(request, 'product added successfully')
        return redirect('index')

    context.update({'categories': categories})
    return render(request, 'addproduct.html', context)

def shop(request):
    context = checksession(request)
    if context is None:
        context = {}
    allproducts = Product.objects.all()
    categories = ProductCategory.objects.all()
    context['productdetails'] = allproducts
    context['alldepartments'] = categories

    return render(request,'products.html',context)


def shopdetail(request, product_id):
    context = checksession(request)

    # Fetch the specific product
    product = Product.objects.get(id=product_id)

    # Fetch the active offer associated with the product (if any)
    offer = Offer.objects.filter(product=product, status=True).first()

    context.update({
        'products': product,
        'offer': offer  # Add offer details to context
    })
    return render(request, 'product-details.html', context)


def add_to_cart(request):
    if request.method == 'POST':
        uid = request.session.get('log_id')
        if uid is None:
            # Redirect the user to login if not authenticated
            return redirect('/login')

        pid = request.POST.get('pid')
        pprice = request.POST.get('price')
        quantity = request.POST.get('quantity')
        total = int(pprice) * int(quantity)

        # Check if the user is authenticated and retrieve their ID
        uid = request.session.get('log_id')
        if uid is None:
            # Redirect the user to login if not authenticated
            return redirect('/login')

        existing_item = productCart.objects.filter(user=Login(id=uid), product_id=pid, Order_status=0).first()

        if existing_item:
            existing_item.Quantity += int(quantity)
            existing_item.save()
            messages.success(request, 'Your Product has been added to the cart successfully.')
        else:
            try:
                productdata = productCart(user=Login(id=uid), product_id=pid, Price=pprice, Quantity=quantity, total=total, Order_id=0, Order_status=0)
                productdata.save()
                messages.success(request, 'Your Product has been added to the cart successfully.')
            except:
                messages.error(request, 'insufficient Quantity Available')
                return redirect('ecommerce')
        return redirect('/ecommerce-cart')
    else:
        # Redirect to the product page if the request method is not POST
        return redirect('ecommerce', id=pid)

from django.shortcuts import render, redirect, get_object_or_404
import razorpay
from .models import productCart, Order
from django.contrib import messages

from django.db import transaction

def ecommerce_cart(request):
    context = checksession(request)
    uid = request.session['log_id']  # Assuming user authentication is in place
    cart_items = productCart.objects.filter(user__id=uid, Order_status=0)  # Filter cart items

    for item in cart_items:
        item.total_price = item.product.price * item.Quantity

    total_price2 = sum(item.product.price * item.Quantity for item in cart_items)
    context.update({'cartdetails': cart_items, 'total_price2': total_price2})

    if request.method == 'POST':
        payment_mode = request.POST.get('payment_mode')  # Get selected payment mode from dropdown

        if payment_mode == 'online':
            # Online payment logic using Razorpay
            client = razorpay.Client(auth=('rzp_test_VQhEfe2NCXbbwI', '2ibreCYL78DA3kjOhobCvz0f'))
            amount = int(total_price2 * 100)  # Convert to paisa
            data = {
                "amount": amount,
                "currency": "INR",
                "receipt": f"order_{uid}",
                "payment_capture": 1
            }

            try:
                razorpay_payment = client.order.create(data=data)
                razorpay_order_id = razorpay_payment['id']

                # Create or fetch an order
                with transaction.atomic():
                    order, created = Order.objects.get_or_create(
                        user=Login(id=uid),
                        razorpay_order_id=razorpay_order_id,
                        defaults={'amount': total_price2, 'payment_mode': 'online'},
                    )

                context.update({
                    'razorpay_payment': {
                        'amount': amount,
                        'order_id': razorpay_order_id,
                        'key': "rzp_test_VQhEfe2NCXbbwI",
                    },
                })
                return render(request, 'cart.html', context)

            except razorpay.errors.BadRequestError as e:
                messages.error(request, f'BadRequestError: {str(e)}')
            except razorpay.errors.ServerError as e:
                messages.error(request, f'ServerError: {str(e)}')
            except Exception as e:
                messages.error(request, f'An unexpected error occurred: {str(e)}')

        elif payment_mode == 'offline':
            # Offline payment logic
            address = request.POST.get("address")
            reference = request.POST.get("reference")
            remark = request.POST.get("remark")

            with transaction.atomic():
                # Create an offline payment order
                order = Order.objects.create(
                    user=Login(id=uid),
                    amount=total_price2,
                    address=address,
                    offline_reference=reference,
                    offline_remarks=remark,
                    payment_mode='offline',  # Indicating offline payment
                    status='Pending',        # Payment is still pending
                )

                # Associate cart items with this order and update their status
                cart_items.update(Order_id=order.id, Order_status=1)

            messages.success(request, "Offline payment details submitted successfully.")
            return redirect('index')  # Redirect to the home page or order details page

        else:
            messages.error(request, "Invalid payment mode selected.")
            return redirect('ecommerce_cart')

    return render(request, 'cart.html', context)

from django.core.mail import send_mail

def success(request):
    response = request.POST
    params_dict = {
        'razorpay_order_id': response['razorpay_order_id'],
        'razorpay_payment_id': response['razorpay_payment_id'],
        'razorpay_signature': response['razorpay_signature'],
    }

    client = razorpay.Client(
        auth=('rzp_test_VQhEfe2NCXbbwI', '2ibreCYL78DA3kjOhobCvz0f')
    )

    try:
        # Verify the payment signature
        client.utility.verify_payment_signature(params_dict)

        # Fetch the existing order
        order = Order.objects.get(razorpay_order_id=response['razorpay_order_id'])

        # Update the payment details
        order.razorpay_payment_id = response['razorpay_payment_id']
        order.razorpay_signature = response['razorpay_signature']
        order.status = 'Paid'
        order.save()

        # Update the cart items' status to indicate they've been paid for
        productCart.objects.filter(user=order.user, Order_status=0).update(Order_status=1, Order_id=order.id)

        # Send a confirmation email
        subject = 'Payment Successful'
        message = f"Dear {order.user.name},\n\n" \
                  f"Your payment for Order ID {order.id} has been successfully processed. Thank you for choosing us!\n\n" \
                  f"Best regards,\nYour Team"
        sender_email = 'dpoza8125@gmail.com'
        recipient_email = [order.user.email]

        send_mail(subject, message, sender_email, recipient_email, fail_silently=False)

        return render(request, 'success.html', {'status': True})

    except razorpay.errors.SignatureVerificationError:
        print("Signature verification failed.")
        return render(request, 'success.html', {'status': False})

    except Exception as e:
        print(f"Error occurred: {str(e)}")
        return render(request, 'success.html', {'status': False})


def increaseitem(request, id):
    try:
        cart_data = productCart.objects.get(id=id, Order_status=0)
        if cart_data.product.quantity > 0:
            cart_data.Quantity += 1
            cart_data.total += cart_data.product.price
            cart_data.save()
            update_product_quantity(cart_data.product, -1)  # Decrease available quantity by 1
            return redirect('ecommerce-cart')
        else:
            messages.error(request, "This product is out of stock.")
    except productCart.DoesNotExist:
        pass
    return render(request, "cart.html")

def decreaseitem(request, id):
    try:
        cart_data = productCart.objects.get(id=id, Order_status=0)
        if cart_data.Quantity > 0:
            cart_data.Quantity -= 1
            cart_data.total -= cart_data.product.price
            cart_data.save()
            update_product_quantity(cart_data.product, 1)  # Increase available quantity by 1
            return redirect('ecommerce-cart')
    except productCart.DoesNotExist:
        pass
    return render(request, "cart.html")


def update_product_quantity(product, quantity_change):
    product.quantity += quantity_change
    product.save()

def removefromcart(request, id):
    uid = request.session['log_id']
    products = productCart.objects.get(id=id, user=uid, Order_status=0)
    products.delete()
    return redirect('/ecommerce-cart')


def complaint_submit(request):
    context = checksession(request)
    uid = request.session['log_id']
    allorder = Order.objects.filter(user=uid)
    context.update({"orderdetails": allorder})

    if request.method == "POST":
        order1 = request.POST.get('orders')
        sub = request.POST.get('subject1')
        desc = request.POST.get('description1')

        complaindata = Complaint(user=Login(id=uid), order=Order(id=order1), subject=sub, description=desc)
        complaindata.save()
        messages.success(request ,'your complain has been sent successfully')
        return redirect('/')

    return render(request, 'complaint.html', context)

def storefeedback(request):
    context = checksession(request)
    uid = request.session.get('log_id')  # Ensure user is logged in and has a session
    user = Login.objects.get(id=uid)

    # Get all products the user has ordered (assuming an Order or ProductCart model)
    allorder = Order.objects.filter(user=uid)
    context.update({"orderdetails": allorder})

    if request.method == 'POST':
        order_id = request.POST.get('orders')
        ratings = request.POST.get('ratings')
        feedback_message = request.POST.get('feedback_message')

        if Feedback.objects.filter(order=order_id).exists():
            messages.error(request, 'you have already filled feedback.')
            return redirect('index')
        else:
        # Assuming 'product' is a ForeignKey in the Feedback model pointing to Product
            review = Feedback.objects.create(
                user=Login(id=uid),
                order=Order.objects.get(id=order_id),
                ratings=ratings,
                comment=feedback_message,
            )

        messages.success(request, "Review is submitted")
        return redirect(index)
    return render(request, 'feedback.html', context)

def payment(request):
    context = checksession(request)
    uid = request.session['log_id']
    orderdata = Order.objects.filter(user=uid)
    context.update({'orderdetails': orderdata})
    return render(request, 'order_history.html', context)

def vieworder(request, id):
    context = checksession(request)
    user_id = request.session['log_id']
    try:
        # Fetch the order
        order = Order.objects.get(id=id, user=user_id)
        orderid = order.id

        # Fetch products associated with the order
        products = productCart.objects.filter(user=user_id, Order_id=orderid, Order_status=1)

        # Add order details and products to the context
        context.update({'order': order, 'orderitems': products})
        return render(request, 'vieworder.html', context)

    except Order.DoesNotExist:
        # Handle the case where the order doesn't exist
        messages.error(request, "Order not found.")
        return redirect('ecommerce_cart')

def farmerproduct(request):
    context = checksession(request)
    profile6= context.get("profile")
    print(profile6)

    if profile6 == None:
        messages.error(request, "please complete your profile.")
        return redirect('addfarmer')

    uid = request.session['log_id']  # Assuming you have user authentication
    products = Product.objects.filter(farmer=uid)

    context.update({"productdetails": products})
    return render(request, 'farmershowproduct.html', context)

def deleteProduct(request, eid):
    object = Product.objects.get(id=eid)
    object.delete()
    messages.success(request, "Product Deleted !")
    return redirect(index)

def showorder(request):
    context = checksession(request)
    profile6 = context.get("profile")
    print(profile6)

    if profile6 == None:
        messages.error(request, "please complete your profile.")
        return redirect('addfarmer')
    uid = request.session['log_id']
    sellers_products = Product.objects.filter(farmer=Login(id=uid))
    getdetails = productCart.objects.filter(product__in = sellers_products , Order_status=1)
    context.update({
        "sellerorderdetails":getdetails
    })
    return render(request, 'farmershoworder.html', context)

def find_products(request):
    context = checksession(request)
    if context is None:
        context = {}

    categories = ProductCategory.objects.all()
    # Get selected property type if any
    category_type = request.GET.get('category_type')
    products = Product.objects.all()
    if category_type:
        products = products.filter(Cate__id=category_type)

    context['productdetails'] = products
    context['alldepartments'] = categories
    return render(request, 'products.html', context)