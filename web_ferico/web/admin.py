from django.contrib import admin

from import_export import resources, fields
from import_export.admin import ImportExportMixin

from .models import Mahasiswa, Jurusan, Berita, Pesan

admin.site.register(Jurusan)
admin.site.register(Mahasiswa)
admin.site.register(Berita)

class PesanAdmin(admin.ModelAdmin):
    # Tampilkan sebagai kolom (Pastikan 'nama' dan 'email' sesuai dengan yang ada di models.py)
    # Kalau di models.py nama field isinya 'isi_pesan' atau 'pesan', tinggal tambahin di sebelah 'email'
    list_display = ('nama', 'email', 'isi_pesan') 
    
    # Tambahkan fitur Search Bar di atas tabel
    search_fields = ('nama', 'email')

    # Batasi jumlah data yang tampil per halaman (Pagination)
    list_per_page = 10

# Daftarkan model Pesan dengan pengaturan PesanAdmin yang baru kita buat
admin.site.register(Pesan, PesanAdmin)