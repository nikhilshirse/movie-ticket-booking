from django.db import models


# Create your models here.
class Customer(models.Model):
    name = models.CharField(max_length=255)
    mobile = models.CharField(max_length=255,unique=True)
    email = models.CharField(max_length=255,unique=True)
    pwd = models.CharField(max_length=255)
    photo = models.ImageField(upload_to="user",blank=True,null=True)
    otp = models.CharField(max_length=255,blank=True,null=True,default="")
    role = models.CharField(max_length=255,default="user")
    def __str__(self):
        return self.name
    
class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    date = models.DateField()
    time = models.TimeField()
    banner = models.ImageField(upload_to="movie", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class Order(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(Customer, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    razorpay_order_id = models.CharField(max_length=100)
    razorpay_payment_id = models.CharField(max_length=100, blank=True, null=True)
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.name} - {self.movie.title}"
    
class Like(models.Model):
    userId = models.CharField(max_length=255)
    movieId = models.CharField(max_length=255)
        
    def __str__(self):
        return self.movieId
    
class Comment(models.Model):
    userId = models.CharField(max_length=255)
    movieId = models.CharField(max_length=255)
    comment = models.CharField(max_length=500)
    def __str__(self):
        return self.comment