import http

from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return HttpResponse(
        "Selamat datang di toko aromas parfume. Refined elegance, crafted through the art of fragrance."
    )


def kontak(request):
    return HttpResponse("Hubungi kami di kontak@aromasparfume.com")


def produk(request):
    return HttpResponse(
        "Daftar produk <br> 1. Arunika <br> 2. Dior Sauvage <br> 3. Scandalous"
    )


def daftar_produk(request, id):
    produk = ["Arunika", "Dior Sauvage", "Scandalous"]
    return HttpResponse(f"Produk {produk[id - 1]}")
