# parser.py

import json # <-- Ganti pustaka XML dengan JSON

def parse_nmap_json(json_file): # <-- Ubah nama fungsi
    """
    Membaca file JSON hasil Nmap dan mengekstrak layanan beserta versinya.
    """
    services_info = []
    try:
        with open(json_file, 'r') as f:
            data = json.load(f)

        # Iterasi melalui struktur data JSON dari hasil nmap
        for host in data.get('scan', {}):
            # Cek protokol TCP yang umum berisi informasi layanan
            tcp_ports = data['scan'][host].get('tcp', {})
            for port in tcp_ports:
                port_info = tcp_ports[port]
                product = port_info.get('product', 'N/A')
                version = port_info.get('version', 'N/A')
                
                # Hanya ambil yang punya informasi produk dan versi
                if product != 'N/A' and version != 'N/A':
                    service_data = {
                        "product": product,
                        "version": version
                    }
                    if service_data not in services_info:
                         services_info.append(service_data)

    except json.JSONDecodeError as e:
        print(f"[!] Gagal mem-parsing file JSON: {e}")
    except FileNotFoundError:
        print(f"[!] File {json_file} tidak ditemukan.")
    except Exception as e:
        print(f"[!] Terjadi error saat parsing: {e}")
        
    return services_info

if __name__ == '__main__':
    # Contoh penggunaan
    services = parse_nmap_json('scan_result.json')
    if services:
        print("[*] Layanan yang teridentifikasi:")
        for svc in services:
            print(f"  - Produk: {svc['product']}, Versi: {svc['version']}")