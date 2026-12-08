from django.shortcuts import render
from .models import Berita, Mahasiswa, Pesan

def home_view(request): # <--- Pastikan nama ini sama persis dengan yang ada di urls.py
    pesan_sukses = False
    
    if request.method == 'POST':
        input_nama = request.POST.get('nama')
        input_email = request.POST.get('email')
        input_pesan = request.POST.get('pesan')
        Pesan.objects.create(nama=input_nama, email=input_email, isi_pesan=input_pesan)
        pesan_sukses = True

    semua_berita = Berita.objects.all().order_by('-tanggal')
    mahasiswa_list = Mahasiswa.objects.all()
    context = {
        'daftar_berita': semua_berita,
                'mahasiswa_list': mahasiswa_list,
    }
    return render(request, 'index.html', context)
