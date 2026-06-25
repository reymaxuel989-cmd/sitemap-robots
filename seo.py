import os
from datetime import datetime

def generate_seo():
    # Minta input domain
    domain = input("Masukkan nama domain Anda (contoh: https://contoh.com): ").strip()
    
    # Ambil semua file .html di folder saat ini
    files = [f for f in os.listdir('.') if f.endswith('.html')]
    
    # 1. Membuat sitemap.xml
    with open("sitemap.xml", "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        f.write('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for file in files:
            # Jika file index.html, gunakan link utama
            url = f"{domain}/{'' if file == 'index.html' else file}"
            f.write('  <url>\n')
            f.write(f'    <loc>{url}</loc>\n')
            f.write(f'    <lastmod>{datetime.now().strftime("%Y-%m-%d")}</lastmod>\n')
            f.write('  </url>\n')
        f.write('</urlset>')
    
    # 2. Membuat robots.txt
    with open("robots.txt", "w") as f:
        f.write("User-agent: *\n")
        f.write("Allow: /\n\n")
        f.write(f"Sitemap: {domain.rstrip('/')}/sitemap.xml")

    print(f"\n[SUKSES] {len(files)} file HTML telah diproses.")
    print("File 'sitemap.xml' dan 'robots.txt' berhasil dibuat di folder ini.")

if __name__ == "__main__":
    generate_seo()
