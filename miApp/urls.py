from django.urls import path
from . import views 

urlpatterns = [
    path('',views.index,name="index"),
    path('detail/<int:product_id>/', views.detail, name="detail"),
    path('category/<str:category_name>/', views.index, name="category_filter")
]
