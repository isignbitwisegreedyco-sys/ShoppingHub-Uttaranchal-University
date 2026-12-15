from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import LoginForm, MyPasswordChangeForm

urlpatterns = [
    path('', views.ProductView.as_view(), name='home'),
    path('product-detail/<int:pk>/', views.ProductDetailView.as_view(), name='product-detail'),
    path('aboutus/', views.aboutus, name='aboutus'),
    path('mobile/', views.mobile, name='mobile'),
    path('laptop/', views.laptop, name='laptop'),
    path('shoes/', views.shoes, name='shoes'),
    path('topwear/', views.top_wear, name='topWear'),
    path('bottomwear/', views.bottom_wear, name='bottomWear'),

    path('add-to-cart/', views.add_to_cart, name='add-to-cart'),
    path('cart/', views.show_cart, name='showcart'),
    path('pluscart/<int:pk>/', views.plus_cart, name='pluscart'),
    path('minuscart/<int:pk>/', views.minus_cart, name='minuscart'),
    path('removecart/<int:pk>/', views.remove_cart, name='removecart'),

    path('buy/<int:pk>/', views.buy_now, name='buy-now'),
    path('paymentdones/<int:pk>/', views.payment_dones, name='paymentdones'),
    path('checkout/', views.checkout, name='checkout'),
    path('paymentdone/', views.payment_done, name='paymentdone'),
    path('orders/', views.orders, name='orders'),

    path('profile/', views.ProfileView.as_view(), name='profile'),
    path('address/', views.address, name='address'),
    path('deleteaddress/<int:pk>/', views.delete_address, name='deleteaddress'),

    path('registration/', views.CustomerRegistrationView.as_view(), name='customerregistration'),
    path('accounts/login/', auth_views.LoginView.as_view(
        template_name='app/login.html',
        authentication_form=LoginForm
    ), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    path('passwordchange/', auth_views.PasswordChangeView.as_view(
        template_name='app/changepassword.html',
        form_class=MyPasswordChangeForm,
        success_url='/passwordchangedone/'
    ), name='changepassword'),
    path('passwordchangedone/', auth_views.PasswordChangeDoneView.as_view(
        template_name='app/passwordchangedone.html'
    ), name='passwordchangedone'),
]
