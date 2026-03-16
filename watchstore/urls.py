
from django.contrib import admin
from django.urls import path
from app import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
     path("login/", views.login_page, name="login"),

    path("signup/", views.signup_page, name="signup"),
    path('admin/', admin.site.urls),
    
    path('',views.home,name='home'),
    path('products/<int:id>/',views.product_detail,name='product'),
    path('add-to-cart/<int:id>/',views.add_to_cart, name='add_to_cart'),
    path('cart/',views.cart,name='cart'),
    path('remove/<int:id>/', views.remove_from_cart, name='remove_from_cart'),
    path('buy/', views.buy_now, name='buy_now'),
]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)