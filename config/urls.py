from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('', views.portfolio, name='portfolio'),
    path('posts/<int:pk>/', views.post_detail, name='post_detail'),
    path('admin/', admin.site.urls),
    path('hello/', views.hello, name='hello'),
]
