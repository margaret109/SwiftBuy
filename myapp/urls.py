from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Root URL opens index by default

    path('', views.index, name='index'),

    path('about/', views.about, name='about'),
    
    path('products/', views.products, name='products'),
]
