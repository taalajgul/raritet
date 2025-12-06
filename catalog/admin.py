from django.contrib import admin

# Register your models here.
from .models import Publisher,Author,Genre,Category,Book
admin.site.register(Publisher)
admin.site.register(Author)
admin.site.register(Genre)
admin.site.register(Category)
admin.site.register(Book)
