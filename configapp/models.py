from django.db import models
from django.conf import settings

class Taxy_cat(models.Model):
    cat = models.CharField(max_length=100)

    context=models.CharField(max_length=100)



    def __str__(self):
        return self.cat


class Client(models.Model):
    username = models.CharField(max_length=100)
    password= models.CharField(max_length=100)
    phone = models.CharField(max_length=255)



    def __str__(self):
        return f"{self.username} "


class Driver(models.Model):
    username = models.CharField(max_length=255)
    password = models.CharField(max_length=100)
    phone = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    taxy_cat = models.ForeignKey(Taxy_cat,on_delete=models.CASCADE)
    car= models.CharField(max_length=255)
    car_number=models.CharField(max_length=8)
    price=models.IntegerField()

    def __str__(self):
        return f"{self.username ,self.taxy_cat, self.price}"

class Deal(models.Model):
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE, null=True, blank=True)
    distance = models.IntegerField()
    category = models.ForeignKey(Taxy_cat, on_delete=models.CASCADE)
    is_accepted = models.BooleanField(default=False)

    @property
    def total_price(self):
        if self.driver:
            return self.driver.price * self.distance
        return 0

    def __str__(self):
        return f"{self.driver} - {self.client}"

class Admin(models.Model):
    username = models.CharField(max_length=255)
    password = models.CharField(max_length=100)


# Create your models here.
