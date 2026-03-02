from django.shortcuts import render, redirect
from .models import Customer,Movie,Like,Comment,Order
from django.http import JsonResponse
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .userAuth import userAuth
from .adminAuth import adminAuth
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
import razorpay
import random

client = razorpay.Client(
  auth=(settings.RAZORPAY_KEY_ID, 
  settings.RAZORPAY_KEY_SECRET)
)

def index(request):
  movieData = Movie.objects.all()
  return render(request, "index.html",{"movieData":movieData})

def offers(request):
  email = request.session.get('email')
  userData = Customer.objects.get(email=email)
  return render(request, "offers.html",{"userData": userData})

def about(request):
  email = request.session.get('email')
  userData = Customer.objects.get(email=email)
  return render(request, "about.html",{"userData": userData})

def contact(request):
  email = request.session.get('email')
  userData = Customer.objects.get(email=email)
  return render(request, "contact.html",{"userData": userData})

def mybooking(request):
  email = request.session.get('email')
  userData = Customer.objects.get(email=email)
  orderData = Order.objects.all()
  return render(request,"MyBooking.html",{"orderData":orderData,"userData": userData})




# @adminAuth
def dashboard(request):
  adminData = Customer.objects.get(email=request.session.get("email"))  
  if request.method == "POST":
    title = request.POST.get("title")
    description = request.POST.get("description")
    price = request.POST.get("price")
    date = request.POST.get("date")
    time = request.POST.get("time")
    banner = request.FILES.get("banner")
    Movie(title = title,description = description,price = price, date = date,time = time ,banner = banner).save()
    messages.error(request, "movie Added Successful")
    return redirect("/dashboard")
  if request.method == "POST":
    movieId = request.POST.get("movieId")
    request.session["movieId"] = movieId
    return redirect("/editMovie")
  if adminData.role=="admin":
    movieData = Movie.objects.all()
    return render(request, "dashboard.html",{"adminData":adminData,  "movieData":movieData})  

def editMovie(request):
  movieData = Movie.objects.get(id= request.session.get("movieId"))
  if request.method=="POST":
    title = request.POST.get("title")
    date = request.POST.get("date")
    time = request.POST.get("time")
    description = request.POST.get("description")
    banner = request.FILES.get("banner")
    movieData.title = title
    movieData.date = date
    movieData.time = time
    movieData.description = description
    movieData.banner = banner
    movieData.save()
    messages.error(request, "Movie Updated Successful")
    return redirect("/dashboard")
  return render(request,"editMovie.html",{"movieData":movieData})

def reg(request):
  if request.method == "POST":    
    name = request.POST.get("name")
    mobile = request.POST.get("mobile")
    email = request.POST.get("email")
    pwd = make_password(request.POST.get("pwd"))
    photo = request.FILES.get("photo")
    if Customer.objects.filter(email=email).exists():
      messages.error(request, "Email Already Registered")
      return redirect("/reg")
    Customer(name=name,mobile=mobile,email=email,pwd=pwd,photo=photo).save()
    messages.success(request, "Registration Successful")
    return redirect("/login")
  return render(request, "reg.html")

@userAuth
def editProfile(request):
  userData = Customer.objects.get(email=request.session['email'])
  if request.method == "POST":    
    name = request.POST.get("name")
    mobile = request.POST.get("mobile")
    email = request.POST.get("email")
    photo = request.FILES.get("photo")
    request.session['email']=email
    userData.name = name
    userData.mobile = mobile
    userData.email = email
    userData.photo = photo
    userData.save()
    messages.success(request, "Profile Update Successful")
    return redirect("/home")
  return render(request, "editProfile.html",{"userData":userData})

def login(request):
  if request.method == "POST":
    email = request.POST.get("email")
    pwd = request.POST.get("pwd")
    try:
      userData = Customer.objects.get(email=email)
      if check_password(pwd, userData.pwd) and userData.role=="user":
        request.session['email'] = userData.email
        request.session['role'] = userData.role
        request.session['user_id'] = userData.id
        messages.success(request, "Login Successs")
        return redirect("/home")
      elif check_password(pwd, userData.pwd) and userData.role=="admin":
        request.session['email'] = userData.email

        request.session['user_id'] = userData.id    
        request.session['role'] = userData.role  
        
        messages.success(request, "Login Successs")
        return redirect("/dashboard")
      else:
        messages.error(request, "Invalid password")
    except Customer.DoesNotExist:
      messages.error(request, "User not found")
  return render(request, "login.html")


def forgotPassword(request):
  if request.method == "POST":
    email = request.POST.get("email")
    try:
      userData = Customer.objects.get(email=email)
      otp = str(random.randint(100000, 999999))
      userData.otp = otp
      userData.save()
      send_mail(
        subject="Password Reset OTP",
        message=f"Your OTP is {otp}",
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[email],
        fail_silently=False
      )
      messages.success(request, "OTP sent to your email")
      return redirect('/verifyOtp')
    except:
      messages.error(request, "Email Not Registered")
  return render(request, "forgotPassword.html")

def verifyOtp(request):
  if request.method == "POST":
    otp = request.POST.get("otp")
    try:
      userData = Customer.objects.get(otp = otp)
      request.session['otp'] = otp
      if userData.otp==otp:
        messages.success(request, "Otp Verified")
      return redirect('/updatePassword')
    except:
      messages.error(request, "Enter Valid OTP")
  return render(request, "verifyOtp.html")

def updatePassword(request):
  if request.method == "POST":
    pwd = request.POST.get("pwd")
    cpwd = request.POST.get("cpwd")
    try:
      userData = Customer.objects.get(otp = request.session.get("otp"))      
      if pwd==cpwd:
        userData.otp = ""
        userData.pwd = make_password(cpwd)
        userData.save()              
      messages.success(request, "Password Has Been Changed")
      return redirect('/login')
    except:
      messages.error(request, "Enter Valid Confirm Password")
  return render(request, "updatePassword.html")

@userAuth
def home(request):
    email = request.session.get('email')
    userData = Customer.objects.get(email=email)
    movieData = Movie.objects.all()
    return render(request, "home.html", {"userData": userData,"movieData":movieData})

@userAuth
def singlePage(request):
    email = request.session.get('email')
    userData = Customer.objects.get(email=email)
    # ALL ORDERS OF USER
    ticketData = Order.objects.filter(user_id=userData.id).select_related('movie')

    return render(request, "singlePage.html", {
        "userData": userData,
        "ticketData": ticketData
    })


def buy_now(request, movie_id):
  email = request.session.get('email')
  userData = Customer.objects.get(email=email)
  movieData = Movie.objects.get(id=movie_id)
  order_amount = int(movieData.price * 100)
  order_currency = 'INR'
  razorpay_order = client.order.create(dict(
    amount=order_amount,
    currency=order_currency,
    payment_capture=1
  ))
  order = Order.objects.create(
    movie_id=movieData.id,
    user_id= request.session.get('user_id'),
    amount=movieData.price,
    razorpay_order_id=razorpay_order['id']
  )
  context = {
    'product': movieData.title,
    'order_id': razorpay_order['id'],
    'amount': order.amount,
    'razorpay_key': settings.RAZORPAY_KEY_ID
  }
  
  return render(request, "payment.html", {"context":context,"movieData":movieData,"userData":userData})


def payment_success(request):
  payment_id = request.GET.get('payment_id')
  order_id = request.GET.get('order_id')
  signature = request.GET.get('signature')
  params_dict = {
    'razorpay_order_id': order_id,
    'razorpay_payment_id': payment_id,
    'razorpay_signature': signature
  }
  try:
    client.utility.verify_payment_signature(params_dict)
    order = Order.objects.get(razorpay_order_id=order_id)
    order.razorpay_payment_id = payment_id
    order.paid = True
    order.save()
    return render(request, "success.html")
  except:
    return render(request, "failed.html")


def logout(request):
  request.session.flush()
  return redirect("/login")