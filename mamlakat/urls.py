from django.urls import path
from .views import *

urlpatterns = [
    path('',MamlakatViewSet.as_view({'post':'create'}))
]