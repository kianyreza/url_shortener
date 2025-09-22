from django.urls import path
from .views import URLCreateView, URLRedirectView

urlpatterns = [
    path('create/', URLCreateView.as_view(), name='create-url'),
    path('<str:short_code>/', URLRedirectView.as_view(), name='redirect-url'),
]