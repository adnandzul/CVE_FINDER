# scanner.py

import nmap
import sys
import json

# Tambahkan parameter 'nmap_arguments'
def scan_target(ip_address, output_filename, nmap_arguments): 
    """
    Menjalankan pemindaian Nmap untuk deteksi layanan dan versi.
    Menyimpan hasil dalam format JSON.
    """
    print(f"[*] Memulai pemindaian Nmap pada target: {ip_address}...")
    print(f"[*] nmap {nmap_arguments} {ip_address}") # Tambahan: info argumen
    nm = nmap.PortScanner()
    try:
        # Gunakan parameter 'nmap_arguments' di sini
        scan_results = nm.scan(ip_address, arguments=nmap_arguments)
        
        with open(output_filename, 'w') as f:
            json.dump(scan_results, f, indent=4)
            
        print(f"[+] Pemindaian selesai. Hasil disimpan di {output_filename}")
        return True
    except nmap.PortScannerError as e:
        print(f"[!] Error Nmap: {e}")
        return False
    except Exception as e:
        print(f"[!] Terjadi error: {e}")
        return False

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Penggunaan: python scanner.py <IP_TARGET>")
    else:
        target_ip = sys.argv[1]
        # Atur argumen default jika file ini dijalankan langsung
        default_args = '-sV -T4'
        scan_target(target_ip, 'scan_result.json', default_args)