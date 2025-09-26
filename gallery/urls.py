from django.urls import path
from . import views

app_name = 'gallery'
urlpatterns = [
    path('', views.gallery_list, name='list'),
    path('photo/<int:pk>/', views.photo_detail, name='detail'),
    path('upload/', views.photo_upload, name='upload'),  # ถ้าต้องการหน้าขึ้นรูป
]
