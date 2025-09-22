from django.shortcuts import get_object_or_404, redirect
from rest_framework import generics, status # <--- status را اضافه کنید
from rest_framework.response import Response # <--- Response را اضافه کنید
from .models import URL
from .serializers import URLSerializer

class URLCreateView(generics.CreateAPIView):
    """
    ویویی برای ساختن یک URL کوتاه جدید.
    اگر URL از قبل وجود داشته باشد، همان را برمی‌گرداند.
    """
    queryset = URL.objects.all()
    serializer_class = URLSerializer

    def create(self, request, *args, **kwargs):
        # ۱. ابتدا چک می‌کنیم که آیا این URL قبلاً ثبت شده است یا خیر
        original_url = request.data.get('original_url')
        if original_url:
            existing_url = URL.objects.filter(original_url=original_url).first()

            # ۲. اگر وجود داشت، همان آبجکت موجود را برمی‌گردانیم
            if existing_url:
                serializer = self.get_serializer(existing_url)
                return Response(serializer.data, status=status.HTTP_200_OK)

        # ۳. اگر وجود نداشت، فرآیند عادی ساخت را ادامه می‌دهیم
        return super().create(request, *args, **kwargs)


class URLRedirectView(generics.GenericAPIView):
    """
    ویویی برای پیدا کردن لینک اصلی از روی کد کوتاه و هدایت کاربر.
    """
    def get(self, request, short_code, *args, **kwargs):
        url_object = get_object_or_404(URL, short_code=short_code)
        return redirect(url_object.original_url)