from posix import O_NOATIME

from django.urls import path

from . import views

urlpatterns = [
    path("", views.index),
    path("produk/", views.produk, name="produk"),
    path("produk/<int:id>/", views.daftar_produk, name="daftar_produk"),
    path("kontak/", views.kontak, name="kontak"),
]
