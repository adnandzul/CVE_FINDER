# main.py

import sys
import os
from scanner import scan_target
from parser import parse_nmap_json
from cve_finder import find_cves_with_ai

def main(target_ip):
    # --- Atur semua konfigurasi di sini ---
    NMAP_ARGUMENTS = '-sV -T4' # <--- UBAH ATAU TAMBAH ARGUMEN DI SINI
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_file_path = os.path.join(script_dir, 'scan_result.json')
    # ----------------------------------------
    
    # 1. Jalankan pemindaian dengan argumen yang sudah ditentukan
    if not scan_target(target_ip, output_file_path, NMAP_ARGUMENTS): # <-- Kirim argumennya
        print("[!] Gagal melakukan pemindaian. Program berhenti.")
        return

    # ... sisa kodenya sama persis ...

    services = parse_nmap_json(output_file_path)
    if not services:
        print("[!] Tidak ada layanan dengan versi yang teridentifikasi. Program berhenti.")
        return
        
    print("\n" + "="*50)
    print("      HASIL ANALISIS POTENSI KERENTANAN (CVE)")
    print("="*50)

    for service in services:
        cve_results = find_cves_with_ai(service)
        print("\n" + "-"*50)
        print(f"Analisis untuk: {service['product']} {service['version']}")
        print("-" * 50)
        print(cve_results)

    print("\n" + "="*50)
    print("[*] Analisis Selesai.")
    print("="*50)


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Penggunaan: python main.py <IP_TARGET>")
        print("Contoh: python main.py 127.0.0.1")
    else:
        ip_address = sys.argv[1]
        main(ip_address)