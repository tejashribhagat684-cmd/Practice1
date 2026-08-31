from django.urls import path
from addtocard import views

urlpatterns = [
    path('', views.addtocard)
]
