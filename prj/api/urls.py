from django.urls import path
from api.views import TestEndpointView, ProductView
urlpatterns = [
    path('home', TestEndpointView.as_view()),
    path('product', ProductView.as_view())
]