from django.db import models

# Create your models here.


class Category(models.Model):
    title = models.CharField(max_length=255)
    image = models.ImageField(upload_to='category/images/')
    slug = models.SlugField(unique=True)
    
    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        related_name='children',
        null=True,
        blank = True
    )
    
    def __str__(self):
        if self.parent:
            return f'{self.parent.title} -> {self.title}'
        return self.title
    
    class Meta:
        verbose_name_plural = 'categories'
    
class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='products')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='products/images/')
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.title
