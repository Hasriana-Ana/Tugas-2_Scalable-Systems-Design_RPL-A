from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.parse
import time
import json

# ==========================================
# STRATEGI CACHING: CONCEPT IMPLEMENTATION
# Caching adalah penyimpanan sementara pada media yang lebih cepat (RAM)
# agar akses data menjadi lebih efisien dan mengurangi beban server utama.
# ==========================================

# 1. Simulasi Sumber Data Utama / Database (Proses Lambat)
DATABASE_UTAMA = {
    "user_1": {"nama": "Hasriana", "role": "Developer"},
    "user_2": {"nama": "Sarlinda Sopalatu", "role": "Designer"},
    "user_3": {"nama": "Al-hizra", "role": "Data Analyst"}
}

# 2. Lapisan Penyimpanan Sementara (Memori Cache - Proses Cepat)
memori_cache = {}

class CacheSimulationHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        query_params = urllib.parse.parse_qs(parsed_path.query)
        
        # Validasi Route Halaman Utama dan Parameter ID
        if parsed_path.path != '/' or 'id' not in query_params:
            self.send_response(400)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b"Format salah! Gunakan format: http://localhost:8080/?id=user_1")
            return

        user_id = query_params['id'][0]
        waktu_mulai = time.time()
        status_cache = ""

        # ==========================================
        # IMPLEMENTASI ALUR CACHE-ASIDE PATTERN
        # 1. Aplikasi memeriksa cache terlebih dahulu.
        # 2. Jika data tidak tersedia (Miss), ambil dari database.
        # 3. Simpan salinan data ke cache untuk request berikutnya.
        # ==========================================
        
        # LANGKAH 1: Cek apakah data sudah tersedia di cache (Cache Hit)
        if user_id in memori_cache:
            # --- CACHE HIT ---
            # Terjadi ketika data sudah tersedia di cache, menghasilkan respons lebih cepat.
            status_cache = "CACHE HIT (Data diambil langsung dari memori cepat)"
            data_user = memori_cache[user_id]
        else:
            # --- CACHE MISS ---
            # Terjadi ketika data belum tersedia di cache. Sistem harus mengambil data dari database.
            status_cache = "CACHE MISS (Data diambil dari database utama - PROSES LAMBAT)"
            
            # Menyimulasikan jeda/beban pencarian database selama 2 detik
            time.sleep(2) 
            data_user = DATABASE_UTAMA.get(user_id)
            
            # LANGKAH 3: Simpan salinan data ke cache jika ditemukan di database
            if data_user:
                memori_cache[user_id] = data_user

        waktu_selesai = time.time()
        durasi_respon = waktu_selesai - waktu_mulai

        # Menyiapkan Struktur Response JSON
        if data_user:
            hasil_output = {
                "sistem_status": "Simulasi Caching Terintegrasi",
                "strategi": "Cache-Aside Pattern",
                "kondisi_cache": status_cache,
                "waktu_respon": f"{durasi_respon:.4f} detik",
                "data": data_user
            }
            self.send_response(200)
        else:
            hasil_output = {"error": f"Data dengan ID {user_id} tidak ditemukan di database."}
            self.send_response(404)

        # Mengirimkan data kembali ke Browser/Client
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps(hasil_output, indent=4).encode('utf-8'))

def jalankan_server():
    alamat_server = ('localhost', 8080)
    httpd = HTTPServer(alamat_server, CacheSimulationHandler)
    print("==================================================================")
    print("   SIMULASI SISTEM CACHING (LOCALHOST:8080)                       ")
    print("==================================================================")
    print(" Server aktif dan berjalan di -> http://localhost:8080")
    print(" Tekan Ctrl + C pada terminal VS Code untuk menghentikan server.")
    print("==================================================================")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n[INFO] Server dihentikan.")

if __name__ == '__main__':
    jalankan_server()