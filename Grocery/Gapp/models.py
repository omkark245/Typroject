from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    CAT=((1,'GROGIES'),(2,'VEGTABLES'),(3,'OTHER'))
    name=models.CharField(max_length=50)
    price=models.FloatField()
    cat=models.IntegerField(verbose_name="Category",choices=CAT)
    pdetails=models.CharField(max_length=100,verbose_name="Product Details")
    is_active=models.BooleanField(default=True)
    pimage=models.ImageField(upload_to="image")

    def __str__(self):
        return self.name
    
class Cart(models.Model):
    pid=models.ForeignKey(Product,on_delete=models.CASCADE,db_column='pid')
    userid=models.ForeignKey(User,on_delete=models.CASCADE,db_column='userid')    
    qty=models.IntegerField(default=1)

class Order(models.Model):
    orderid=models.CharField(max_length=50)
    pid=models.ForeignKey(Product,on_delete=models.CASCADE,db_column='pid')
    userid=models.ForeignKey(User,on_delete=models.CASCADE,db_column='userid')    
    qty=models.IntegerField(default=1)   
    amt=models.FloatField(default=0) 

class OrderHistory(models.Model):
    orderid=models.CharField(max_length=50)
    pid=models.ForeignKey(Product,on_delete=models.CASCADE,db_column='pid')
    userid=models.ForeignKey(User,on_delete=models.CASCADE,db_column='userid')    
    qty=models.IntegerField(default=1)   
    amt=models.FloatField(default=0)
    date=models.DateTimeField(auto_now_add=True)  

class UserInfo(models.Model):
    userid=models.ForeignKey(User,on_delete=models.CASCADE,db_column='userid')
    uimage=models.ImageField(upload_to="pimage")  
    address=models.CharField(max_length=100)
    mobile=models.IntegerField(default=1)  


    