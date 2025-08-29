from django.db import models
class Tag(models.Model):
    name=models.CharField(max_length=28)
class Category(models.Model):
    name=models.CharField(max_length=50)
class Tag(models.Model):
    name=models.CharField(max_length=28)
class Product(models.Model):
    name = models.CharField(max_length=20)
    price=models.DecimalField(decimal_places=2,max_digits=6)
    stock=models.IntegerField()
    description=models.TextField()
    category=models.ForeignKey(Category,null=True, on_delete=models.PROTECT)
    tags=models.ManyToManyField(Tag, blank=True)

def __str__(self):
    return self.name


class CartItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.quantity} x {self.product.name}'









