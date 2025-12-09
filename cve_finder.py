import os
import google.generativeai as genai
from dotenv import load_dotenv

# Muat environment variable dari file .env
load_dotenv()

def find_cves_with_ai(service_info):
    """
    Menggunakan AI (Gemini) untuk mencari CVE berdasarkan informasi layanan.
    """
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("API Key Gemini tidak ditemukan. Pastikan ada di file .env")
            
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash')

        # Membuat prompt yang jelas untuk AI
        prompt = f"""
        Anda adalah seorang analis keamanan siber.
        Berdasarkan informasi software berikut:
        - Produk: {service_info['product']}
        - Versi: {service_info['version']}

        Dari hasil nmap tersebut, Identifikasi dan Berikan daftar 3 CVE (Common Vulnerabilities and Exposures) dari setiap kerentanan pada versi tersebut dengan CVE teratas yang paling relevan dan kritis.
        Pastikan mendapatkan CVE dari :
        - https://www.cve.org/

        Kemudian berikan link Exploit DB yang sesuai dengan CVE tersebut dari :
        - https://www.exploit-db.com/
        Pastikan link atau tautannya sesuai jangan sampai salah

        Untuk setiap CVE, tuliskan informasi berikut dalam format yang jelas:
        - CVE ID: (Contoh: CVE-2021-44228)
        - Sumber : (Contoh : https://www.cve.org/)
        - Deskripsi Singkat: (Penjelasan singkat tentang kerentanan)
        - Link Exploit DB: (Contoh: https://www.exploit-db.com/exploits/50665)
        Berikan jawaban dalam format teks yang mudah dibaca.
            Gunakan format berikut untuk setiap CVE:
            CVE ID: <CVE_ID>
            Sumber: <Sumber_CVE>
            Deskripsi Singkat: <Deskripsi_Kerentanan>
            Link Exploit DB: <Link_Exploit_DB>
    
            Berikan hanya 3 CVE teratas yang paling relevan dan kritis untuk software dan versi yang diberikan.
            
            Catatan Penting:
            - Pastikan untuk memeriksa kembali semua link dan informasi yang diberikan.
            - Jika tidak ada CVE yang ditemukan, berikan pernyataan yang jelas.

        Output :
        - Semua output harus dengan style font yang standard, jangan bold
        - Tidak perlu menggunakan narasi "Saya adalah seorang analis keamanan siber...", namun langsung ke output CVE yang diminta.
        """

        print(f"\n[*] Mencari CVE untuk {service_info['product']} versi {service_info['version']} menggunakan AI...")
        response = model.generate_content(prompt)
        
        return response.text
        
    except Exception as e:
        return f"[!] Terjadi error saat menghubungi API AI: {e}"

if __name__ == '__main__':
    # Contoh penggunaan
    contoh_servis = {"product": "Apache httpd", "version": "2.4.41"}
    hasil_cve = find_cves_with_ai(contoh_servis)
    print(hasil_cve)