"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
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
from core import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path("", views.home, name="home"),
    path("services/blasting-painting/", views.service_detail, {"service_slug": "blasting-painting"}, name="service-blasting-painting"),
    path("services/protective-coatings/", views.service_detail, {"service_slug": "blasting-painting"}, name="service-protective-coatings"),
    path("services/scaffolding/", views.service_detail, {"service_slug": "scaffolding"}, name="service-scaffolding"),
    path("services/metal-construction-welding/", views.service_detail, {"service_slug": "metal-welding"}, name="service-metal-welding"),
    path("services/rope-access/", views.service_detail, {"service_slug": "rope-access"}, name="service-rope-access"),
    path("services/thermal-insulation/", views.service_detail, {"service_slug": "thermal-insulation"}, name="service-thermal-insulation"),
    path("products/", views.product, name="product"),
    path("products/services/<slug:category_slug>/", views.product_category, name="product-category"),
    path("products/item/<slug:product_slug>/", views.product_detail, name="product-detail"),
    path("cart/", views.cart, name="cart"),
    path("cart/add/<slug:product_slug>/", views.cart_add, name="cart-add"),
    path("careers/", views.careers, name="careers"),
    path("vacancies/", views.vacancies, name="vacancies"),
    path("clients-partners/", views.clients_partners, name="clients_partners"),

]
from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(
        settings.STATIC_URL,
        document_root=settings.BASE_DIR / "core" / "static",
    )
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
