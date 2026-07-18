"""
URL configuration for NutriChild project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from _user_management import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.log_in, name='log_in'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.log_out, name='logout'),
    path('accounts/login/', views.log_in, name='account_login'),
    path('accounts/register/', views.register, name='account_register'),
    path('accounts/profile/', views.profile, name='account_profile'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('child-form/', views.child_form, name='child_form'),
    path('child-list/', views.child_list, name='child_list'),
    path('child-detail/<int:child_id>/', views.child_detail, name='child_detail'),
    path('child-update/<int:child_id>/', views.child_update, name='child_update'),
    path('child-delete/<int:child_id>/', views.child_delete, name='child_delete'),
    path('nutrition-form/', views.nutrition_form, name='nutrition_form'),
    path('nutrition-list/', views.nutrition_list, name='nutrition_list'),
    path('nutrition-detail/<int:nutrition_id>/', views.nutrition_detail, name='nutrition_detail'),
    path('nutrition-update/<int:nutrition_id>/', views.nutrition_update, name='nutrition_update'),
    path('nutrition-delete/<int:nutrition_id>/', views.nutrition_delete, name='nutrition_delete'),
    path('donation-details/<int:donation_id>/', views.donation_details, name='donation_details'),
    path('donation-update/<int:donation_id>/', views.donation_update, name='donation_update'),
    path('donation-delete/<int:donation_id>/', views.donation_delete, name='donation_delete'),
    path('donation-form/', views.donation_form, name='donation_form'),
    path('donation-list/', views.donation_list, name='donation_list'),
    path('sponsor-cd/<int:sponsor_id>/', views.sponsor_cd, name='sponsor_cd'),
    path('sponsor-update/<int:sponsor_id>/', views.sponsor_update, name='sponsor_update'),
    path('sponsor-delete/<int:sponsor_id>/', views.sponsor_delete, name='sponsor_delete'),
    path('sponsor-form/', views.sponsor_form, name='sponsor_form'),
    path('sponsor-list/', views.sponsor_list, name='sponsor_list'),
    
    # path('signup/', views.signup, name='signup'),
]
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
