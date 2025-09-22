from django.db import models
import string
import random
# Create your models here.


def generate_short_code():
    length = 6
    characters = string.ascii_letters + string.digits
    while True:
        short_code = ''.join(random.choices(characters, k=length))
        if not URL.objects.filter(short_code=short_code).exists():
            return short_code

class URL(models.Model):
    original_url = models.URLField(unique=True)
    short_code = models.CharField(max_length=15, unique=True, default=generate_short_code)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.original_url} -> {self.short_code}"